import unittest
import app as a


class Tests(unittest.TestCase):
    def test_exclusion(self):
        index = a.fit({"a":["x","y"], "b":["y","z"]})
        self.assertEqual(a.recommend(index, ["x"]), ["y","z"])
        self.assertEqual(a.recommend(index, [], 1), ["y"])

    def test_unseen_target(self):
        self.assertEqual(a.evaluate({"a":["x","y"]}, 1)["cosine"], 0)

    def test_limit(self):
        with self.assertRaises(ValueError):
            a.recommend({}, [], 0)
