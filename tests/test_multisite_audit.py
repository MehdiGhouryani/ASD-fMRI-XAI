import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from audit_multisite_outputs import audit, check_manifest, check_table


class MultisiteAuditTests(unittest.TestCase):
    def test_missing_tables_are_not_passed(self):
        with tempfile.TemporaryDirectory() as tmp:
            result = audit(Path(tmp))
            self.assertEqual(result["missing_tables"], 8)
            self.assertEqual(result["scientific_validation"], "pending_manual_review")

    def test_probability_and_row_count_checks(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "table.csv"
            path.write_text("edge,p_value,q_fdr\none,0.2,0.4\ntwo,2,NA\n", encoding="utf-8")
            result = check_table(path, 3)
            self.assertEqual(result["status"], "review_required")
            self.assertEqual(result["probability_checks"]["p_value"]["invalid"], 1)
            self.assertEqual(result["probability_checks"]["q_fdr"]["missing"], 1)
            self.assertIn("row_count_differs_from_report", result["issues"])
            self.assertNotIn("one", json.dumps(result))

    def test_valid_table_structure_not_scientific_validation(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "table.csv"
            path.write_text("edge,p_value\none,0.5\ntwo,0.1\n", encoding="utf-8")
            self.assertEqual(check_table(path, 2)["status"], "structurally_checked")

    def test_manifest_duplicate_and_conflict(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "cohort.csv"
            path.write_text("id,dx\nprivateA,1\nprivateA,2\nprivateB,2\n", encoding="utf-8")
            result = check_manifest(path, "id", "dx", "1", "2")
            self.assertEqual(result["unique_subjects"], 2)
            self.assertEqual(result["conflicting_group_rows"], 1)
            self.assertEqual(result["status"], "review_required")
            self.assertNotIn("privateA", json.dumps(result))

    def test_manifest_one_group_never_passes(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "cohort.csv"
            path.write_text("id,dx\nprivateA,1\n", encoding="utf-8")
            result = check_manifest(path, "id", "dx", "1", "2")
            self.assertEqual(result["groups"]["Control"], 0)
            self.assertEqual(result["status"], "review_required")


if __name__ == "__main__":
    unittest.main()
