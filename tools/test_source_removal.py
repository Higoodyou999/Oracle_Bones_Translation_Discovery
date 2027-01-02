"""Regression tests for the published V7.11 comparison, independent of the private model."""
import copy
import unittest
from xml.etree import ElementTree as ET
if __package__:
    from . import source_removal as r
else:
    import source_removal as r


class RemovalTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = r.verify_files()

    def test_position_accounting(self):
        a = r.paired(self.data["histograms"]["word"]["counts"])
        b = r.paired(self.data["histograms"]["source"]["counts"])
        self.assertAlmostEqual(a["points"], 100 * 124 / 22476)
        self.assertEqual(a["points"], b["points"])
        self.assertGreater(a["se"], b["se"])
        self.assertEqual((a["groups"], b["groups"]), (813, 2970))

    def test_group_multiplicity(self):
        self.assertEqual(r.paired([[5, 1, 0, 3, 2], [4, 0, 1, 1, 1]]),
                         r.paired([[5, 1, 0, 3, 1], [5, 1, 0, 3, 1], [4, 0, 1, 1, 1]]))
        for bins in ([], [[5, 1, 2, 3, 3]], [[0, 0, 0, 0, 2]], [[1, 0, 0, 0, 1]]):
            with self.assertRaises(ValueError):
                r.paired(bins)

    def test_zero_or_missing(self):
        for bad in ([], [1]*13, [None]+[1]*13, [0]+[1]*13, [1]*13 + [False], [468]*14):
            with self.assertRaises(ValueError):
                r.check_ranks(bad)
        for key in (3, 4):
            item = [1]*14
            item[key] = 0
            self.assertFalse(r.check_ranks(item)["local"])

    def test_inclusive_cutoffs_and_every_view(self):
        row = [5]*4 + [10] + [20]*9
        self.assertTrue(r.check_ranks(row)["local"])
        self.assertFalse(r.check_ranks(row)["strict"])
        self.assertTrue(r.check_ranks([1]*4 + row[4:])["strict"])
        for j in range(len(row)):
            changed = row.copy()
            changed[j] += 1
            self.assertFalse(r.check_ranks(changed)["local"], j)

    def test_independent_deletion_worlds(self):
        for v in ([3, 2, 1, 1, 4], [1, 1, 4, 1, 3]):
            self.assertTrue(r.check_ranks(v + [19]*9)["local"])
        with self.assertRaises(ValueError):
            r.sites(self.data, 0, "missing")

    def test_competing_rites(self):
        dao = r.sites(self.data, 0, "禱")
        self.assertEqual([x["grammar"] for x in dao], [212, 46, 19])
        self.assertEqual([x["stable"] for x in dao], [True, False, False])
        self.assertEqual([x["source"] for x in dao], [True, True, True])
        self.assertEqual(dao[-1]["source_plate"], "H22913")
        guan = r.sites(self.data, 1, "祼")[0]
        self.assertEqual((guan["combined"], guan["after"], guan["source_plate"]), (14, 109, "H30941"))
        self.assertEqual([x["combined"] for x in r.sites(self.data, 1, "歲")], [207, 3])
        self.assertEqual(r.shortlist(self.data)[1]["modern"], "燎")

    def test_wrong_heading_and_label_leaks(self):
        for mutate in (lambda d: d["comparisons"][0]["sites"][0]["nearest"].__setitem__(0, "H30940"),
                       lambda d: d["comparisons"][1]["order"].reverse(),
                       lambda d: d["comparison"]["addition"]["first"].__setitem__(0, 160),
                       lambda d: d["screen"]["metadata"].update(included=1),
                       lambda d: d["guard"]["hidden"]["all"].update(correct=1),
                       lambda d: d["screen"]["groups"].update(checked=1)):
            data = copy.deepcopy(self.data)
            mutate(data)
            with self.assertRaises(ValueError):
                r.validate(data)

    def test_published_chart(self):
        rendered = r.chart(self.data)
        doc = ET.fromstring(rendered)
        words = "".join(doc.itertext())
        for label in ("H30940", "H32645", "H32673", "H4493", "H8032", "祼", "禱", "歲", "109"):
            self.assertIn(label, words)
        self.assertNotIn(b"<image", rendered)
        self.assertNotIn(b"<script", rendered)
        self.assertEqual(doc.attrib["role"], "img")


if __name__ == "__main__":
    unittest.main()
