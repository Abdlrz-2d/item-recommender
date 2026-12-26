"""Item-based recommendation for implicit, time-ordered feedback."""
import argparse
import csv
import math
from collections import Counter, defaultdict


def histories(path):
    users = defaultdict(list)
    with open(path, encoding="utf-8-sig", newline="") as stream:
        for row in csv.DictReader(stream):
            user, item = row["user"].strip(), row["item"].strip()
            if user and item and item not in users[user]:
                users[user].append(item)
    return users


def fit(users):
    audience = defaultdict(set)
    for user, items in users.items():
        for item in items:
            audience[item].add(user)
    return audience


def recommend(index, seen, k=3, baseline=False):
    if k < 1:
        raise ValueError("k must be positive")
    known = set(seen) & index.keys()
    scores = Counter()
    for item, fans in index.items():
        if item in known:
            continue
        scores[item] = sum(len(fans & index[s]) / math.sqrt(len(fans)*len(index[s]))
                           for s in known) if not baseline else 0
    return sorted(scores, key=lambda i: (-scores[i], -len(index[i]), i))[:k]


def evaluate(users, k):
    train = {u: items[:-1] if len(items)>1 else items for u, items in users.items()}
    index = fit(train)
    targets = [(train[u], items[-1]) for u, items in users.items() if len(items)>1]
    if not targets:
        raise ValueError("No users with two distinct events")
    return {name: sum(t in recommend(index, s, k, base) for s,t in targets)/len(targets)
            for name, base in [("cosine", False), ("popularity", True)]}


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--csv", default="events.csv")
    p.add_argument("--user", default="u1")
    p.add_argument("--k", type=int, default=2)
    args = p.parse_args()
    users = histories(args.csv)
    print("Hit rate at", args.k, evaluate(users, args.k))
    print("Suggestions", recommend(fit(users), users.get(args.user, []), args.k))
