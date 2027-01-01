"""Validate outcome pairing, macro weights, the missing-answer tests and the figure."""
import copy
import unittest
import xml.etree.ElementTree as ET
if __package__:
    from . import missing_answer as m
else:
    import missing_answer as m


class Withdrawals(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.info, cls.data = m.load()
        cls.raw = (m.PATH / "missing-answer.csv").read_bytes().replace(b"\r\n", b"\n")

    def test_both_rankings_and_sign_of_change(self):
        obj = m.compare(self.data["main", "object", "all"])
        labels = m.compare(self.data["main", "label", "all"])
        self.assertEqual((obj["units"], obj["wins"], obj["losses"]), (713, 347, 153))
        self.assertEqual((labels["units"], labels["up"], labels["down"]), (541, 90, 71))
        self.assertLess(labels["macro"], 0)
        self.assertGreater(obj["macro"], 0)
        self.assertEqual(obj["micro"], labels["micro"])
        self.assertAlmostEqual(obj["micro"], 194/5269)
        self.assertGreater(obj["leave"][0], 0)

    def test_mistakes_without_the_answer(self):
        self.assertEqual(self.info["samples"]["main"]["hidden"]["7"]["removed"], 1)
        bad = copy.deepcopy(self.info)
        bad["samples"]["main"]["hidden"]["7"]["removed"] = 0
        with self.assertRaises(ValueError): m.verify(bad, self.data)

    def test_single_label_is_not_independent(self):
        v = m.compare(self.data["main", "label", "sui"])
        self.assertEqual((v["earlier"], v["now"], v["wins"], v["losses"]), (23, 25, 3, 1))
        self.assertIsNone(v["leave"])

    def test_rare_consistency(self):
        v = m.compare(self.data["main", "label", "rare"])
        self.assertEqual((v["up"], v["down"], v["tied"]), (12, 28, 124))
        self.assertEqual((v["wins"], v["losses"]), (22, 40))
        self.assertLess(v["leave"][1], 0)

    def test_change_direction(self):
        for rows in self.data.values():
            a, b = m.compare(rows), m.compare(rows, "joint", "previous")
            self.assertEqual(a["wins"], b["losses"])
            self.assertAlmostEqual(a["macro"], -b["macro"])

    def test_reserve_stays_separate(self):
        t = m.compare(self.data["reserve", "object", "all"], "small")
        self.assertEqual((t["earlier"], t["now"], t["n"]), (417, 413, 477))
        self.assertEqual(m.compare(self.data["reserve", "label", "sui"])["n"], 1)

    def test_panel_names_and_whole_counts(self):
        head, row, *_ = self.raw.splitlines()
        pieces = row.split(b",")
        for j, value in [(1, b"tag"), (3, b"0"), (3, b"-10"), (4, b"0.1"), (3, b"10000")]:
            altered = pieces.copy()
            altered[j] = value
            with self.assertRaises(ValueError): m.paired(head + b"\n" + b",".join(altered))
        with self.assertRaises(ValueError): m.paired(self.raw + row + b"\n")
        with self.assertRaises(ValueError): m.paired(self.raw.replace(b"unit", b"name", 1))
        with self.assertRaises(ValueError): m.compare([])

    def test_no_dropped_or_misaligned_partition(self):
        key = ("main", "object", "rare")
        altered = dict(self.data)
        del altered[key]
        with self.assertRaises(ValueError): m.verify(self.info, altered)
        altered[key] = self.data[key][1:]
        with self.assertRaises(ValueError): m.verify(self.info, altered)

    def test_impossible_acceptances(self):
        for k in ("absent", "wrong", "removed", "inspect", "first", "five"):
            v = self.info["samples"]["main"]["positions"]["all"].copy()
            v[k] = v["n"]+1
            with self.assertRaises(ValueError): m.check_summary(v)

    def test_disjoint_review_outcomes(self):
        v = dict(n=5, menu=3, first=2, five=2, inspect=0, wrong=1, absent=2,
                 removed=0, threeOut=0)
        m.check_summary(v)
        m.check_summary(dict(v, inspect=2))
        for change in (dict(inspect=3), dict(wrong=2), dict(absent=3)):
            with self.assertRaises(ValueError):
                m.check_summary({**v, "inspect": 2, **change})
        r = self.info["samples"]["protected"]["positions"]["all"]
        self.assertEqual((r["inspect"], r["wrong"], r["absent"]), (310, 0, 1))

    def test_chart(self):
        m.verify_files()
        svg = m.figure(self.data)
        ET.fromstring(svg)
        for s in ("+3.68","-2.29","-6.30","-4.28"):
            self.assertIn(s, svg)


if __name__ == "__main__":
    unittest.main()
