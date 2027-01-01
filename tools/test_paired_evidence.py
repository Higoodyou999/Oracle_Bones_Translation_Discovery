"""Adversarial checks for the aggregate tables in notebook 72."""
import unittest
from xml.etree import ElementTree as ET

import paired_evidence as p


class PairedEvidence(unittest.TestCase):
    def setUp(self):
        self.d = p.read()

    def reject(self, branch, **items):
        branch.update(items)
        with self.assertRaises(ValueError):
            p.validate(self.d)

    def test_mixed_and_repeated_denominators(self):
        self.assertEqual(p.paired(self.d["roles"]["positions"]["ritual"]),
                         dict(n=203, before=151, after=177, won=34, lost=8))
        self.assertEqual(p.paired(self.d["roles"]["positions"]["time"]),
                         dict(n=14, before=10, after=10, won=1, lost=1))
        self.assertEqual([p.control(x) for x in self.d["roles"]["control"]],
                         [(47, 113), (44, 113), (42, 113)])
        self.assertEqual([t["both"] for t in self.d["roles"]["both"]], [5, 1, 2, 4])

    def test_weighted_position_accuracy(self):
        observed = p.balance(self.d["roles"]["positions"], 2)
        self.assertAlmostEqual(observed, (10/14 + 177/203)/2)
        self.assertNotAlmostEqual(observed, 187/217)

    def test_empty_and_corrupt_tables(self):
        for bins in ([0]*7, [0]*9, [0]*7+[False], [0]*7+[-1]):
            with self.assertRaises(ValueError):
                p.paired(bins)
        with self.assertRaises(ValueError):
            p.balance(dict(time=[0]*8, ritual=[1]*8), 0)

    def test_paired_transition(self):
        self.assertEqual(p.compare(self.d["reference"]["studies"][0]),
                         dict(both=53, gained=19, lost=4, neither=103))
        self.reject(self.d["reference"]["studies"][1], gained=11)

    def test_impossible_menu(self):
        self.reject(self.d["reference"]["trial"][1], sui=747)

    def test_self_contradictory_winner(self):
        self.reject(self.d["reference"]["trial"][3], first="焚")

    def test_unpaired_directions(self):
        self.reject(self.d["retrieval"]["known"], mutual=57)

    def test_inserted_decoys(self):
        self.reject(self.d["retrieval"]["panels"], tried=901)

    def test_duplicated_plates(self):
        self.reject(self.d["retrieval"]["pool"], greedy=10)

    def test_impossible_pair(self):
        self.reject(self.d["roles"]["both"][0], both=11)

    def test_control_omission(self):
        del self.d["roles"]["control"][1]["classes"]["RT"]
        with self.assertRaises(ValueError):
            p.validate(self.d)

    def test_claim(self):
        self.reject(self.d["roles"]["open"], accepted=1)

    def test_figure(self):
        root = ET.fromstring(p.figure(p.verify_files()))
        labels = "".join(root.itertext())
        self.assertIn("177 / 203", labels)
        self.assertIn("2 / 20", labels)


if __name__ == "__main__":
    unittest.main()
