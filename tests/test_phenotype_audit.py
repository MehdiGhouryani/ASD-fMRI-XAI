import json
import tempfile
import unittest
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from audit_phenotype import audit


class PhenotypeAuditTests(unittest.TestCase):
    def test_cohort_filters_and_aggregate_only_output(self):
        csv_text = (
            "SUB_ID,DX_GROUP,AGE_AT_SCAN,FILE_ID,func_mean_fd,SITE_ID,ADOS_TOTAL\n"
            "001,1,10,site_001,0.10,NYU,12\n"
            "002,2,12,no_filename,0.10,NYU,-9999\n"
            "003,2,6.47,site_003,0.05,UM,\n"
        )
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "phenotype.csv"
            path.write_text(csv_text, encoding="utf-8")
            result = audit(path)
            self.assertEqual(result["rows"], 3)
            self.assertEqual(result["groups"], {"ASD": 1, "Control": 2, "Unknown": 0})
            self.assertEqual(result["selection_scenarios"]["age_7_64_file_id_fd_le_0_2"]["n"], 1)
            self.assertEqual(result["selection_scenarios"]["file_id_fd_le_0_2_any_age"]["n"], 2)
            self.assertEqual(result["selection_scenarios"]["age_le_12_file_id_fd_le_0_2"]["n"], 2)
            self.assertNotIn("SUB_ID", json.dumps(result))
            self.assertNotIn("001", json.dumps(result))

    def test_child_qc_and_ados_reliability_are_separate(self):
        csv_text = (
            "SUB_ID,DX_GROUP,AGE_AT_SCAN,FILE_ID,func_mean_fd,SITE_ID,"
            "qc_func_rater_2,qc_func_rater_3,ADOS_TOTAL,ADOS_RSRCH_RELIABLE,ADOS_MODULE\n"
            "001,1,10,site_001,0.10,NYU,OK,OK,12,1,3\n"
            "002,2,11,site_002,0.10,UM,maybe,OK,-9999,-9999,\n"
            "003,2,11,site_003,0.10,UM,OK,fail,-9999,-9999,\n"
            "004,1,13,site_004,0.10,NYU,OK,OK,14,1,4\n"
        )
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "phenotype.csv"
            path.write_text(csv_text, encoding="utf-8")
            result = audit(path)
            subsets = result["selection_scenarios"]
            self.assertEqual(subsets["age_le_12_file_id_fd_le_0_2"]["n"], 3)
            self.assertEqual(subsets["age_le_12_file_id_fd_le_0_2_rater2_ok"]["n"], 2)
            self.assertEqual(subsets["age_le_12_file_id_fd_le_0_2_rater3_ok"]["n"], 2)
            self.assertEqual(subsets["age_le_12_file_id_fd_le_0_2_both_raters_ok"]["n"], 1)
            reliable = result["clinical_score_availability"]["child_candidate_reliable_only"]["ADOS_TOTAL"]["groups"]
            self.assertEqual(reliable, {"ASD": 1, "Control": 0, "Unknown": 0})
            self.assertFalse(result["reported_193_child_cohort_reconciliation"]["quality_checked_column_present"])
            self.assertNotIn("001", json.dumps(result))

    def test_missing_optional_columns(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "minimal.csv"
            path.write_text("DX_GROUP,AGE_AT_SCAN\n1,9\n2,14\n", encoding="utf-8")
            result = audit(path)
            self.assertEqual(result["rows"], 2)
            self.assertEqual(result["selection_scenarios"]["all"]["n"], 2)
            self.assertEqual(result["selection_scenarios"]["file_id_fd_le_0_2_any_age"]["n"], 0)


if __name__ == "__main__":
    unittest.main()
