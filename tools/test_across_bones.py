"""Rebuild the public statistics, including empty tests and erroneous inputs."""
import copy
import unittest
import xml.etree.ElementTree as ET

if __package__:
    from . import across_bones as a
else:
    import across_bones as a


class Across(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.info, cls.data = a.verify_files()

    def test_all_eight_paired_outcomes(self):
        self.assertEqual(a.compare([(1,) * 8])["both"], 2)
        for x, expected in [(0, "neither"), (1, "neither"), (2, "gained"), (3, "gained"),
                            (4, "lost"), (5, "lost"), (6, "both"), (7, "both")]:
            counts = [0] * 8
            counts[x] = 1
            result = a.compare([counts])
            self.assertEqual(result[expected], 1)
            self.assertIsNone(result["leaveOne"])

    def test_one_sign_cannot_explain_the_increase(self):
        z = a.compare(a.cohort(self.data))
        self.assertEqual(z["directions"], {"same": 54, "gained": 38})
        self.assertEqual(z["neither"], 106)
        self.assertAlmostEqual(z["leaveOne"][0], 50 / 174)
        self.assertAlmostEqual(z["leaveOne"][1], 57 / 176)
        self.assertAlmostEqual(z["macro"], 0.31956521739130433)

    def test_reverse_order(self):
        q = a.cohort(self.data, "separate", 1)
        x, y = a.compare(q), a.compare(q, base="balanced", new="earlier")
        self.assertEqual((x["gained"], x["lost"]), (11, 1))
        self.assertEqual((x["gained"], x["lost"]), (y["lost"], y["gained"]))
        self.assertAlmostEqual(x["macro"], -y["macro"])
        self.assertAlmostEqual(x["leaveOne"][0], -y["leaveOne"][1])

    def test_absent_group_has_no_rate(self):
        q = a.compare(a.cohort(self.data, "separate", 8))
        self.assertEqual(q["trials"], 0)
        self.assertIsNone(q["net"])
        self.assertIsNone(q["macro"])
        self.assertIsNone(q["leaveOne"])

    def test_unfavourable_results(self):
        z = a.compare(a.cohort(self.data, "separate", 8, 445, "all"))
        self.assertEqual((z["earlier"], z["later"], z["trials"]), (16, 15, 18))
        x = a.compare(a.cohort(self.data, "main", 8, 445, "common"))
        self.assertEqual((x["gained"], x["lost"]), (356, 111))
        self.assertEqual(self.info["checks"]["main"]["masks"]["7"]["review"]["outside"], 1)

    def test_malformed_csv(self):
        cols = ",".join(a.FIELDS + a.BINS) + "\n"
        line = "main,8,60,rare,1,0,0,0,0,0,0,0,1\n"
        for invalid in (line + line, line.replace("8,60", "8,59"), line.replace("rare,1", "rare,0"),
                        line.replace("0,0,0", "0,0,-1"), line.strip() + ",extra", "broken"):
            with self.assertRaises(ValueError):
                a.decode((cols + invalid).encode("ascii"))

    def test_reject_unsupported_claims(self):
        for key, val in [("score", 9), ("extraVotes", 1), ("assigned", True), ("completeShapePasses", 1)]:
            bad = copy.deepcopy(self.info)
            bad["h32673"][key] = val
            with self.assertRaises(ValueError):
                a.verify(bad, self.data)

    def test_denominators_and_thresholds(self):
        for key in ("inside", "excluded", "threshold"):
            bad = copy.deepcopy(self.info)
            bad["checks"]["separate"]["masks"]["1"]["review"][key] += 1
            with self.assertRaises(ValueError):
                a.verify(bad, self.data)

    def test_svg_and_settings(self):
        tree = ET.fromstring(a.figure(self.data))
        self.assertTrue(tree.tag.endswith("svg"))
        self.assertIn("75 / 181", "".join(tree.itertext()))
        with self.assertRaises(ValueError):
            a.cohort(self.data, settings=6)
        with self.assertRaises(ValueError):
            a.cohort(self.data, menu=999)
        with self.assertRaises(ValueError):
            a.compare([], base="earlier", new="earlier")


if __name__ == "__main__":
    unittest.main()
