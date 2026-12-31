"""Check the same paired counts the reader displays. No archive or network required."""
import json
import unittest

if __package__:
    from . import neighbours as nb
else:
    import neighbours as nb


class ReaderResults(unittest.TestCase):
    def setUp(self):
        self.d = json.loads(nb.DATA.read_bytes())

    def reject(self, *path):
        obj = self.d
        for k in path[:-1]:
            obj = obj[k]
        obj[path[-1]] += 1
        with self.assertRaises(ValueError):
            nb.validate(self.d)

    def test_tasks_prefer_different_methods(self):
        nb.validate(self.d)
        bank = self.d["primary"]
        self.assertEqual(nb.compare(bank, "same")[0], ("center", 1493, 2366))
        self.assertEqual(nb.compare(bank, "anchored")[0], ("shared", 792, 1356))
        self.assertEqual(nb.compare(bank, "exact")[0], ("mean", 386, 519))
        self.assertEqual(nb.compare(bank, "anchored", True)[0], ("shared", 792, 2366))
        with self.assertRaises(ValueError):
            nb.compare(bank, "answer")

    def test_alternate_boxes_use_same_queries(self):
        self.assertEqual(nb.compare(self.d["reboxed"])[0], ("shared", 126, 170))
        self.assertEqual(nb.compare(self.d["reboxed"], include_missing=True)[0][-1], 2366)

    def test_paired_gain_uses_losses(self):
        x = self.d["primary"]["methods"]["local"]["withExtraImages"]
        self.assertEqual((x["gain"], x["loss"]), (63, 53))
        self.assertEqual(nb.paired_changes(782, 792, x, 2366), 10)

    def test_corrupt_pair(self):
        self.reject("primary", "methods", "local", "withExtraImages", "gain")

    def test_inconsistent_coverage(self):
        self.reject("additional", "context", "rare", 2)

    def test_loss_reporting(self):
        self.reject("removal", "held", "correctLost")

    def test_empty_sheet_count(self):
        self.reject("inventory", "noUsableRows")

    def test_reused_image_count(self):
        self.reject("pages", "counters", "reuse")

    def test_unassigned_results_never_promote_themselves(self):
        self.reject("reader", "newReadings")

    def test_pages_cannot_train_the_model(self):
        self.reject("pages", "modelExamples")

    def test_reject_boolean_counts(self):
        x = dict(both=1, gain=True, loss=1, neither=1)
        with self.assertRaises(ValueError):
            nb.paired_changes(2, 2, x, 4)


if __name__ == "__main__":
    unittest.main()
