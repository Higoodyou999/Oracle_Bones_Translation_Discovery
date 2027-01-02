"""Source dependence, absent answers, selectors and grouped resampling."""
from copy import deepcopy
import unittest
from xml.etree import ElementTree as ET

if __package__:
    from . import shared_vote as v
else:
    import shared_vote as v


class SharedVote(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = v.verify_files()

    def test_support(self):
        a = v.stress(self.data)
        self.assertEqual([a[k][0] for k in ("original", "nearest", "all_nine")], [7, 4, 1])
        self.assertEqual([a[k][1] for k in ("original", "nearest", "all_nine")],
                         [[4,1,5], [6,1,7], [7,2,8]])
        self.assertEqual(a["nearest"][2], a["original"][2])

    def test_orders(self):
        for group in ("clear", "objects", "context"):
            for key in ("images", "context", "combined", "nearest", "wide"):
                rows = v.select(self.data, key, group)
                self.assertEqual(len(rows), 17)
                self.assertEqual(rows, sorted(rows, key=lambda z: (-z[1],z[2],z[3])))
        self.assertEqual(v.select(self.data)[0], ("禱",3,5,20))
        self.assertEqual(v.select(self.data, "nearest")[0][1], 2)
        self.assertEqual(v.select(self.data, "context", "objects"),
                         v.select(self.data, "context", "context"))

    def test_hidden(self):
        self.assertEqual(v.triples(self.data, "hidden", repeat=0), (248,50,0))
        self.assertEqual(v.triples(self.data, "hidden", repeat=4), (248,29,0))
        self.assertEqual(v.triples(self.data, "hidden", repeat=6), (248,7,0))
        self.assertEqual(v.triples(self.data, "hidden", repeat=6, cross=True), (248,3,0))
        self.assertEqual(v.triples(self.data, "present", repeat=6, cross=True), (248,22,22))

    def test_rare(self):
        self.assertEqual(v.triples(self.data, rare=True), (84,33,22))
        self.assertEqual(v.triples(self.data, "hidden", rare=True), (84,20,0))
        self.assertEqual(v.triples(self.data, "hidden", first=True), (332,70,0))
        self.assertEqual(v.triples(self.data, "missing", first=True), (134,20,0))

    def test_followup_is_conditional(self):
        full = v.triples(self.data, "present")
        for k in range(7):
            n, calls, right = v.triples(self.data, repeat=k)
            self.assertEqual(n,248)
            self.assertLess(n,full[0])
            self.assertLessEqual(right, calls)

    def test_examples(self):
        moon, rain, name = self.data["illustrations"]
        self.assertEqual(moon["combined"], [1]*9)
        self.assertEqual(rain["original"], [1]*9)
        self.assertEqual(rain["images"], [1]*9)
        self.assertEqual(sum(z<=10 for z in rain["context"]), 4)
        self.assertEqual(name["images"][4],88)

    def test_wrong_input_rejected(self):
        for options in [dict(mode="other"), dict(repeat=-1), dict(repeat=7), dict(repeat=True)]:
            with self.assertRaises(ValueError):
                v.triples(self.data, **options)
        with self.assertRaises(ValueError):
            v.select(self.data, "truth")
        with self.assertRaises(ValueError):
            v.interval(self.data, draws=0)

    def test_ink_counts(self):
        a = v.ink_summary(self.data)
        self.assertAlmostEqual(a["delta_pp"], 15800/4892)
        self.assertAlmostEqual(a["equal_object_pp"], 3.52735, places=5)
        self.assertEqual(a["gain"]-a["loss"], a["blended"]-a["original"])
        self.assertEqual(v.interval(self.data, 50), v.interval(self.data, 50))
        self.assertEqual(v.interval({"ink":[[1,0,1,0,0]]}, 40), (100,100))

    def test_bad_bins(self):
        for table in [[[1,0,0,0,0]], [[-1,1,0,1,0]], [[1,1,0,False,1]], [[1,2,3]],
                      [[1,0,1,0,0],[4,0,1,0,0]]]:
            with self.assertRaises(ValueError):
                list(v.objects({"ink":table}))

    def test_immutability(self):
        before = deepcopy(self.data)
        v.validate(self.data)
        self.assertEqual(before,self.data)

    def test_claims_and_labels(self):
        for path, new in [
            (("accepted",),1), (("passageChanges",),1), (("objects",0),"H32673"),
            (("drawings",2),1), (("trials",1,"known"),49), (("trials",2,"rank",0),0),
            (("trials",7,"score",1),23057), (("actions",0,"combined",0),True),
            (("illustrations",0,"combined",6),6), (("actions",0,"context",1),1),
            (("samples","all_clean",1),16318), (("triples",0,7),2),
        ]:
            d = deepcopy(self.data)
            sub = d
            for part in path[:-1]:
                sub = sub[part]
            sub[path[-1]] = new
            with self.subTest(path=path), self.assertRaises(ValueError):
                v.validate(d)

    def test_figure(self):
        fig = ET.fromstring(v.figure(self.data))
        self.assertEqual(fig.attrib["role"],"img")
        self.assertEqual(len(fig.findall("{*}title")),1)
        self.assertTrue(all(h in "".join(fig.itertext()) for h in self.data["objects"]))


if __name__ == "__main__":
    unittest.main()
