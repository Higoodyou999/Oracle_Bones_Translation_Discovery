"""Tests for the public form and context comparisons."""
from copy import deepcopy
import unittest
from xml.etree import ElementTree as ET

if __package__:
    from . import form_transfer as study
else:
    import form_transfer as study


class TransferResults(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = study.verify_files()

    def test_paired_totals(self):
        v = study.summary(self.data["counts"])
        self.assertEqual((v["forms"], v["n"]), (520, 7977))
        self.assertEqual((v["intact"], v["random"], v["form"]), (6340, 5949, 4607))
        self.assertEqual((v["lost"], v["gain"], v["extra_loss"]), (1774, 41, 1342))
        self.assertAlmostEqual(v["balanced"]["intact"], 0.4951555036643041)
        self.assertAlmostEqual(v["balanced"]["form"], 0.4106187176468067)

    def test_top_five(self):
        v = study.summary(self.data["counts"], 5)
        self.assertEqual(v["intact"], 7224)
        self.assertEqual(v["form"], 6168)
        self.assertEqual(v["random"], 7029.75)
        self.assertEqual(v["extra_loss"], 861.75)

    def test_multiple_and_unequal_forms(self):
        a = [2, 1, 1, 0, 0, 16, 1, 1, 0, 0, 16, 1]
        b = [1, 2, 0, 1, 0, 8, 0, 0, 1, 1, 10, 0]
        x = study.summary([a, b])
        self.assertEqual(x["form"], 2)
        self.assertAlmostEqual(x["balanced"]["form"], 2 / 3)
        self.assertEqual(x["n"], 4)
        self.assertEqual(x["random"], 2.5)

    def test_inconsistent_records(self):
        for idx, value in [(0, 0), (1, 0), (2, 2), (3, 1), (4, -1), (5, 17), (7, 0), (11, True)]:
            row = [1, 1, 1, 0, 0, 16, 1, 1, 0, 0, 16, 1]
            row[idx] = value
            with self.subTest(index=idx):
                with self.assertRaises(ValueError):
                    study.summary([row])
        for rows in ([], [[1, 1]], [[1] * 13]):
            with self.assertRaises(ValueError):
                study.summary(rows)
        with self.assertRaises(ValueError):
            study.summary(self.data["counts"], threshold=2)

    def test_resampling_preserves_direction(self):
        a, b = study.without_one(self.data["counts"])
        self.assertLess(a, b)
        self.assertLess(b, -14.8)
        x = study.resample(self.data["counts"], repetitions=200, seed=0)
        self.assertEqual(x, study.resample(self.data["counts"], repetitions=200, seed=0))
        self.assertLess(x[1], 0)
        with self.assertRaises(ValueError):
            study.without_one([[1, 1, 1, 0, 0, 16, 1, 1, 0, 0, 16, 1]])

    def test_no_form_and_two_passages(self):
        table = self.data["contexts"]
        second = table["H32673.2.6"]["words"]
        self.assertIn("伐", table["H32673.1.3"]["words"])
        self.assertEqual(second["尞"]["form"], 57)
        self.assertEqual(second["禱"]["form"], 0)
        self.assertIsNone(second["禱"]["alternative"])
        self.assertEqual(table["H30765.1.10"]["words"]["擒"]["wording"], [34, 61, 88, 88])

    def test_holdouts_and_rejections(self):
        stats = study.decision(self.data)
        self.assertEqual(stats, dict(first=-5, five=6, rare=2, clean=-14, novel=-16, form=-6, wrong_avoided=3))
        self.assertEqual(self.data["held"]["novel_clean"]["common"]["n"], 11484)
        self.assertEqual(self.data["model"]["selected"]["intact"]["first"], 18183)
        self.assertEqual(self.data["model"]["selected"]["challenge"]["first"], 4604)

    def test_claim_guard(self):
        for path, value in [
            (("confirmed",), 1),
            (("shared_positions",), 1),
            (("checks", "strict_different", "qualified"), 1),
            (("held", "clean", "common", "gain"), 144),
            (("contexts", "H32673.2.6", "words", "禱", "form"), 1),
            (("cohorts", "natural", "n"), 301),
        ]:
            src = deepcopy(self.data)
            item = src
            for key in path[:-1]:
                item = item[key]
            item[path[-1]] = value
            with self.subTest(path=path):
                with self.assertRaises(ValueError):
                    study.audit(src)

    def test_figure(self):
        root = ET.fromstring(study.chart(self.data))
        self.assertEqual(root.attrib["role"], "img")
        self.assertTrue(root.attrib["aria-labelledby"])
        text = "".join(root.itertext())
        for token in ("7,977", "4,607", "1,342", "伐", "擒", "11 / 14", "2 / 14"):
            self.assertIn(token, text)


if __name__ == "__main__":
    unittest.main()
