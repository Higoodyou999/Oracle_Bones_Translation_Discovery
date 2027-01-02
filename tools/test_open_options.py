"""Regression tests for the anonymous family counts and the reading boundary."""
import copy
import unittest
from xml.etree import ElementTree
if __package__:
    from . import open_options as study
else:
    import open_options as study


class TestJointResults(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.record = study.verify_files()

    def test_kept(self):
        result = study.summarize(self.record["groups"]["kept"])
        self.assertEqual([result[k] for k in ["both", "added", "lost", "neither"]], [82, 87, 20, 240])
        self.assertEqual(result["groups_with_events"], [97, 187, 151])
        self.assertEqual(result["higher"] + result["lower"], 98)
        self.assertAlmostEqual(result["equal_family"][2], 0.3961756373937676)

    def test_reverse(self):
        for rows in self.record["groups"].values():
            for a, b in [(0, 1), (0, 2), (1, 2)]:
                v, w = study.summarize(rows, a, b), study.summarize(rows, b, a)
                self.assertEqual((v["higher"], v["added"]), (w["lower"], w["lost"]))
                self.assertEqual(v["events"][a]+v["added"]-v["lost"], v["events"][b])

    def test_weights(self):
        rows = [[1, 0, 0, 0, 0, 8, 0, 0, 0], [2, 1, 0, 0, 0, 0, 0, 0, 0]]
        result = study.summarize(rows)
        self.assertEqual(result["groups"], 3)
        self.assertEqual(result["positions"], 10)
        self.assertEqual(result["events"][2] / 10, 0.8)
        self.assertAlmostEqual(result["equal_family"][2], 1/3)
        self.assertEqual(result["higher"], 1)

    def test_bad_patterns(self):
        one = [1, 0, 0, 0, 1, 0, 0, 0, 0]
        for rows in ([], [one, one], [one[:-1]], [[1]+[0]*8], [[0]+one[1:]]):
            with self.assertRaises(ValueError):
                study.summarize(rows)
        for x in (-1, False, True, 1.0, "1"):
            with self.assertRaises(ValueError):
                study.summarize([[x]+one[1:]])
        for a, b in ((1, 1), (False, 2), (0, -1), (3, 2)):
            with self.assertRaises(ValueError):
                study.summarize([one], a, b)

    def test_changing_labels(self):
        for key, item, changed in [("open", "confirmed", 1), ("open", "no_match", 11),
                                    ("open", "changed", False), ("per_word", "焚", [4, 1, 2]),
                                    ("rare", "positions", 48), ("errors", "田", 4)]:
            d = copy.deepcopy(self.record)
            d[key][item] = changed
            with self.assertRaises(ValueError):
                study.validate(d)

    def test_distinct_absent_sets(self):
        check = study.validate(self.record)
        self.assertEqual(check["removed"]["events"], [3, 4, 0])
        self.assertEqual(check["outside"]["events"], [13, 22, 6])
        self.assertEqual(check["unfamiliar"]["events"], [0, 5, 1])
        self.assertEqual(check["outside"]["bins"][6:], [4, 2])
        self.assertEqual((check["outside"]["added"], check["outside"]["lost"]), (4, 11))

    def test_equal_margins_do_not_mean_equal_pairs(self):
        match = study.summarize([[1, 1, 0, 0, 0, 0, 1, 0, 0]])
        trade = study.summarize([[1, 0, 1, 0, 0, 1, 0, 0, 0]])
        self.assertEqual(match["events"], trade["events"])
        self.assertEqual(match["added"], 0)
        self.assertEqual(trade["added"], 1)
        self.assertEqual(trade["higher"], 0)

    def test_chart(self):
        node = ElementTree.fromstring(study.figure(study.validate(self.record)))
        self.assertEqual(node.get("role"), "img")
        self.assertIn("169 of 429", node.find("{*}desc").text)
        self.assertEqual(len(node.findall(".//{*}script")), 0)


if __name__ == "__main__":
    unittest.main()
