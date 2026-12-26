# Item Recommender

Rank unseen items from ordered implicit feedback with cosine similarity.

## Quick start

Use Python 3.12 from the repository root. The offline demo uses the standard library.

```sh
python app.py
python -m unittest -v
```

Additional example (see prerequisites below):

```sh
python app.py --user u2 --k 3
```

## How it works

Read user,item rows in event order. Hold out the last distinct item per eligible user. Compare hit rate with popularity. Unknown users receive popular items.

See [app.py](app.py) for `recommend` and [test_app.py](test_app.py) for the 3 tests.

## Reference run

Synthetic hit rate at two: 0.875 versus 0.625 for popularity.

## Scope

Eight fictional users. Per-user holdout does not enforce a global time cutoff. New items have no interaction history.
