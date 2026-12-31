"""Mutate copies of the aggregate counts. No dataset, network or package install is required."""
import json
import unittest
from contextlib import redirect_stdout
from io import StringIO
from unittest.mock import patch

if __package__:
    from . import shape_controls as sc
else:
    import shape_controls as sc


class ShapeChecks(unittest.TestCase):
    def setUp(self):
        self.main = json.loads(sc.COUNTS.read_bytes())
        self.coverage = json.loads(sc.COVERAGE.read_bytes())

    def rejects(self, values, field, bad=None):
        values[field] = bad if bad is not None else values[field] + 1
        with self.assertRaises(ValueError):
            sc.validate(self.main, self.coverage)

    def test_recover_totals_without_image_files(self):
        result, coverage = sc.verify_files()
        all_rows = sc.cohort(coverage)
        self.assertEqual((all_rows["queries"], all_rows["hits"]), (26679, [18168, 18994, 19638]))
        self.assertEqual((all_rows["gains"], all_rows["losses"]), (2060, 590))
        self.assertEqual(result["screen"]["strict"], 0)
        self.assertEqual(sc.cohort(coverage, "absent")["queries"], 955)

    def test_not_all_known_words_were_fitted(self):
        rec = sc.cohort(self.coverage, "withheld")
        self.assertEqual((rec["queries"], rec["hits"]), (9156, [5104, 5520, 5882]))
        self.assertEqual((rec["gains"], rec["losses"]), (998, 220))
        self.assertEqual(rec["stages"]["survive"], {"hits": 2660, "errors": 320, "hiddenErrors": 1370})
        self.assertEqual(sc.cohort(self.coverage, "fitted")["stages"]["strict"]["hiddenErrors"], 2)
        with self.assertRaises(ValueError):
            sc.cohort(self.coverage, "unknown")

    def test_missing_reference_cannot_be_recovered(self):
        self.rejects(self.coverage["counts"]["held"]["absent"]["hits"], 1)

    def test_aliased_success_is_not_literal_success(self):
        self.rejects(self.main["recognition"]["external"]["HY"][2], "success", 5437)

    def test_correct_target_removed_has_its_own_denominator(self):
        self.rejects(self.coverage["counts"]["additional"]["absent"]["stages"]["stable"], "hiddenErrors")

    def test_no_double_counting_of_joins(self):
        self.rejects(self.main["inspection"]["formula"], "linked")

    def test_changed_denominator(self):
        self.rejects(self.main["recognition"]["rounds"]["additional"], "available")

    def test_losses_must_remain_visible(self):
        self.rejects(self.main["recognition"]["rounds"]["held"], "lost", 0)

    def test_class_distribution(self):
        self.rejects(self.coverage["strictLabels"], "貞")

    def test_control_false_positive(self):
        self.rejects(self.main["deletion"]["held"]["stages"]["strict"], "forced", 0)

    def test_specialist_requires_same_targets(self):
        self.rejects(self.main["narrow"]["counts"]["sharedTest"]["broad"]["other"], 1)

    def test_open_set_cannot_inherit_known_results(self):
        self.rejects(self.main["screen"], "strict", 431)

    def test_no_unreported_discovery(self):
        self.rejects(self.main, "confirmed")

    def test_no_file_links_in_data(self):
        self.rejects(self.main, "path", "not a source path")

    def test_no_nonfinite_values(self):
        self.rejects(self.main["screen"], "threshold", float("nan"))

    def test_booleans_are_not_counts(self):
        self.rejects(self.main, "confirmed", False)

    def test_absent_denominator_has_no_hidden_answer(self):
        buf = StringIO()
        with patch("sys.argv", ["shape_controls.py", "--family", "absent"]), redirect_stdout(buf):
            sc.main()
        self.assertEqual(buf.getvalue().count("not applicable"), 3)
        self.assertIn("955 queries", buf.getvalue())


if __name__ == "__main__":
    unittest.main()
