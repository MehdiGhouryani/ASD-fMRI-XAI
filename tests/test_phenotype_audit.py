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
            self.assertNotIn("SUB_ID", json.dumps(result))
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
