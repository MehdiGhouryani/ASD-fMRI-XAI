import json
import tempfile
import unittest
import zipfile
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from audit_results_archive import audit


class ArchiveAuditTests(unittest.TestCase):
    def make_archive(self, path):
        with zipfile.ZipFile(path, "w") as archive:
            archive.writestr(
                "subject_file_matching.csv",
                "SUB_ID,subject_id,DX_GROUP,AGE_AT_SCAN,func_mean_fd,has_fmri,has_t1,has_both\n"
                "101,101,1,10,0.08,True,True,True\n"
                "102,102,2,12,0.06,False,True,False\n",
            )
            archive.writestr(
                "processed_subjects.csv",
                "subject_id,group,n_timepoints,n_rois,mean_abs_offdiag_fc\n"
                "101,ASD,176,400,0.2\n",
            )
            archive.writestr("fmri_path_audit.csv", "subject_id,status\n101,FOUND_BY_FILENAME\n102,MISSING\n")
            archive.writestr("T1_QC_summary.csv", "subject_id,label\n101,1\n")
            archive.writestr("ROI_timeseries/0000101_Schaefer_timeseries.npy", b"test")
            archive.writestr("connectivity_matrices/0000101_FC_pearson.npy", b"test")

    def test_aggregate_counts_and_redaction(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "results.zip"
            self.make_archive(path)
            result = audit(path)
            self.assertEqual(result["cohort"]["n"], 2)
            self.assertEqual(result["cohort"]["groups"]["ASD"], 1)
            self.assertEqual(result["cohort"]["groups"]["Control"], 1)
            self.assertEqual(result["processed_fMRI"]["n"], 1)
            self.assertEqual(result["processed_fMRI"]["groups"]["Control"], 0)
            self.assertNotIn("subject_id", json.dumps(result))
            self.assertFalse(result["privacy_flags"]["publish_archive_as_is"])

    def test_missing_optional_files(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "empty.zip"
            with zipfile.ZipFile(path, "w") as archive:
                archive.writestr("notes.txt", "no tables")
            result = audit(path)
            self.assertEqual(result["cohort"]["n"], 0)
            self.assertEqual(result["processed_fMRI"]["n"], 0)


if __name__ == "__main__":
    unittest.main()
