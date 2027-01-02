"""Recovery of joint counts, group weights and rejection of broken controls."""
import copy
from fractions import Fraction
import unittest
from xml.etree import ElementTree as ET

if __package__:
    from . import mark_windows as m
else:
    import mark_windows as m


class TestMarks(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = m.verify_files()
        cls.results = m.validate(cls.data)

    def test_references(self):
        for key, expected in (("available", [134, 59, 119, 51]), ("rare", [20, 4, 20, 4]),
                              ("unfamiliar", [83, 18, 78, 16])):
            row = self.results[key]
            self.assertEqual([row[k] for k in ("gained", "lost", "higher", "lower")], expected)

    def test_balance(self):
        for name, numbers in (("rare", (63, 2)), ("available", (148, 486)), ("both", (58, 2))):
            a = m.paired(self.data["first"][name], m.FIRST, "expanded", "balanced")
            self.assertEqual((a["gained"], a["lost"]), numbers)
            b = m.paired(self.data["first"][name], m.FIRST, "balanced", "expanded")
            self.assertEqual((a["gained"], a["lost"], a["higher"]), (b["lost"], b["gained"], b["lower"]))

    def test_context(self):
        self.assertEqual(self.results["endings"]["hits"], [102, 107, 104, 104])
        self.assertEqual(self.results["pairs"]["hits"], [1285, 1290, 1287, 1287])
        self.assertEqual(self.results["endings"]["groups"], 101)
        self.assertEqual(self.results["day"]["groups"] + self.results["stem"]["groups"], 102)
        self.assertEqual(self.results["day"]["lost"], 1)
        self.assertEqual(self.results["stem"]["lost"], 0)

    def test_unequal_numbers(self):
        result = m.paired([[1, 0, 1, 1, 1], [2, 2]], ["old", "new"], "old", "new")
        self.assertEqual(result["groups"], 3)
        self.assertEqual(result["n"], 6)
        self.assertEqual(result["equal"], [Fraction(1, 4), Fraction(2, 3)])
        self.assertEqual(result["hits"], [3, 2])

    def test_swap(self):
        row = m.paired([[1, 1, 2]], ["a", "b"], "a", "b")
        self.assertEqual((row["higher"], row["lower"]), (0, 0))
        self.assertEqual((row["gained"], row["lost"]), (1, 1))

    def test_bad_input(self):
        for rows in ([], [[1]], [[0, 2]], [[False, 1]], [[1, True]], [[2, 0.2]],
                     [[1, 0], [3, 0]], [[2, 2, 1]], [[2, -1]], [[3, 4]], [[2, "x"]]):
            with self.subTest(rows=rows), self.assertRaises(ValueError):
                m.paired(rows, ["a", "b"], "a", "b")
        with self.assertRaises(ValueError):
            m.paired([[1, 0]], m.FIRST, "early", "early")

    def test_changed_data(self):
        for k, val in [("study", {"expanded": 0}), ("disputed", {"confirmed": 1}),
                       ("cases", {"misleading_pieces": 4}), ("first", {"unfamiliar": [[1, 0]]}),
                       ("second", {"stem": [[1, 1]]})]:
            d = copy.deepcopy(self.data)
            d[k].update(val)
            with self.subTest(key=k), self.assertRaises(ValueError):
                m.validate(d)

    def test_figure(self):
        svg = ET.fromstring(m.figure(self.results))
        self.assertEqual(svg.attrib["role"], "img")
        self.assertIn("6,566", "".join(svg.itertext()))
        self.assertEqual(svg.attrib["aria-labelledby"], "title desc")
        self.assertEqual([el.attrib.get("href") for el in svg.iter() if "href" in el.attrib], [])


if __name__ == "__main__":
    unittest.main()
