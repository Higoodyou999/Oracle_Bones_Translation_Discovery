"""Public data, paired differences, resampling and claim checks."""
import unittest
from copy import deepcopy

if __package__:
    from . import context_holdout as study
else:
    import context_holdout as study


class ContextTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = study.verify_files()

    def test_counts(self):
        summary = study.validate(self.data)
        self.assertEqual(summary["refit"]["hits"], [2208, 2394, 2492])
        self.assertEqual(summary["main"]["groups"], 1540)
        rare = study.paired(self.data["histograms"]["thin"], 1, 2)
        self.assertEqual(rare["gained"] - rare["lost"], -6)

    def test_same_object_opposite_changes(self):
        group = [[3, 0, 1, 0, 0, 1, 0, 0, 0]]
        out = study.paired(group)
        self.assertEqual((out["n"], out["groups"], out["gained"], out["lost"]), (6, 3, 3, 3))
        self.assertEqual(out["tied"], 3)
        self.assertEqual(study.resample(out, repeats=200), (0, 0))

    def test_bootstrap_repeats(self):
        s = study.paired(self.data["histograms"]["thin"])
        low, high = study.resample(s, 300)
        self.assertEqual((low, high), study.resample(s, 300))
        self.assertLess(low, 0)
        self.assertGreater(high, 0)

    def test_reject_corrupt_histogram(self):
        good = [2, 1, 0, 0, 2, 0, 1, 1, 0]
        for row in [good[:-1], [True, *good[1:]], [0, *good[1:]], [-1, *good[1:]], [2] + [0] * 8]:
            with self.assertRaises(ValueError):
                study.paired([row])
        with self.assertRaises(ValueError):
            study.paired([good, good])
        with self.assertRaises(ValueError):
            study.paired([good], 1, 1)

    def test_reject_promotion_or_missing_comparison(self):
        for k in ["unresolved", "offered", "image_checks", "unchanged"]:
            d = deepcopy(self.data)
            d["cautions"][k] += 1
            with self.assertRaises(ValueError):
                study.validate(d)
        d = deepcopy(self.data)
        d["h32673"]["𠬝"][5] = 1
        with self.assertRaises(ValueError):
            study.validate(d)

    def test_no_added_evidence_from_changing_the_filter(self):
        d = deepcopy(self.data)
        d["petition"][1][0] = 1
        with self.assertRaises(ValueError):
            study.validate(d)
        d = deepcopy(self.data)
        d["histograms"]["long"][0][0] += 2
        with self.assertRaises(ValueError):
            study.validate(d)


if __name__ == "__main__":
    unittest.main()
