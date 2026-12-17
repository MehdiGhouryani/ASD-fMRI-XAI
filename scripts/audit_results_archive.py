#!/usr/bin/env python3
"""Aggregate-only audit for an ABIDE results ZIP."""
import argparse
import ast
import csv
import hashlib
import io
import json
import re
import statistics
import zipfile
from pathlib import Path


def read_rows(archive, name):
    if name not in archive.namelist():
        return []
    with archive.open(name) as raw:
        return list(csv.DictReader(io.TextIOWrapper(raw, encoding="utf-8-sig", newline="")))


def number(value):
    try:
        value = float(str(value).strip())
        return None if value <= -999 else value
    except (TypeError, ValueError):
        return None


def truth(value):
    return str(value).strip().lower() in {"1", "true", "yes", "y"}


def summary(values):
    if not values:
        return None
    return {"n": len(values), "min": round(min(values), 4),
            "median": round(statistics.median(values), 4), "max": round(max(values), 4)}


def group_counts(values):
    result = {"ASD": 0, "Control": 0}
    for value in values:
        value = str(value).strip()
        if value in {"1", "ASD"}:
            result["ASD"] += 1
        elif value in {"2", "0", "Control", "TD"}:
            result["Control"] += 1
    return result


def audit(path):
    digest = hashlib.sha256(path.read_bytes()).hexdigest()
    with zipfile.ZipFile(path) as archive:
        names = {x.filename for x in archive.infolist() if not x.is_dir()}
        cohort = read_rows(archive, "subject_file_matching.csv")
        processed = read_rows(archive, "processed_subjects.csv")
        inventory = read_rows(archive, "fmri_path_audit.csv")
        t1_qc = read_rows(archive, "T1_QC_summary.csv")

        available = {k: {"ASD": 0, "Control": 0} for k in ("fMRI", "T1", "both")}
        ages, fds, processed_ages, processed_fds = [], [], [], []
        by_id = {r.get("subject_id", "").strip(): r for r in cohort}
        for row in cohort:
            group = "ASD" if row.get("DX_GROUP", "").strip() == "1" else (
                "Control" if row.get("DX_GROUP", "").strip() == "2" else None)
            if group:
                for key, col in (("fMRI", "has_fmri"), ("T1", "has_t1"), ("both", "has_both")):
                    available[key][group] += int(truth(row.get(col)))
            for col, target in (("AGE_AT_SCAN", ages), ("func_mean_fd", fds)):
                value = number(row.get(col))
                if value is not None:
                    target.append(value)

        for row in processed:
            source = by_id.get(row.get("subject_id", "").strip())
            if source:
                for col, target in (("AGE_AT_SCAN", processed_ages), ("func_mean_fd", processed_fds)):
                    value = number(source.get(col))
                    if value is not None:
                        target.append(value)

        statuses = {}
        for row in inventory:
            key = row.get("status", "UNKNOWN").strip() or "UNKNOWN"
            statuses[key] = statuses.get(key, 0) + 1

        ts_count = sum(n.startswith("ROI_timeseries/") and n.endswith("_Schaefer_timeseries.npy") for n in names)
        fc_count = sum(n.startswith("connectivity_matrices/") and n.endswith("_FC_pearson.npy") for n in names)
        cache = [n for n in names if n.startswith("nilearn_cache/") and n.endswith("/metadata.json")]
        extraction = None
        if cache:
            meta = json.loads(archive.read(cache[0]))
            args = meta.get("input_args", {})
            raw = args.get("parameters", "{}")
            try:
                params = ast.literal_eval(raw) if isinstance(raw, str) else raw
            except (ValueError, SyntaxError):
                params = {}
            extraction = {
                "confounds_supplied": args.get("confounds") not in (None, "None"),
                "sample_mask_supplied": args.get("sample_mask") not in (None, "None"),
                "tr_seconds": params.get("t_r"),
                "high_pass_hz": params.get("high_pass"),
                "low_pass_hz": params.get("low_pass"),
                "detrend": params.get("detrend"),
                "standardize": params.get("standardize"),
                "smoothing_fwhm": params.get("smoothing_fwhm"),
            }

        report = archive.read("overall_report.txt").decode("utf-8", "replace") if "overall_report.txt" in names else ""
        run_date = next((x.split(":", 1)[1].strip() for x in report.splitlines()
                         if x.startswith("Run date (local runtime):")), None)
        t1_match = re.search(r"Actual T1 NIfTI files discovered:\s*(\d+)", report)
        expected = [
            "FC_mean_Control.csv", "FC_difference_ASD_minus_Control.csv",
            "edgewise_FC_group_statistics_FDR.csv", "top_30_edges_by_FDR.csv",
            "ROI_temporal_variability_group_statistics.csv", "classification_CV_metrics.json",
        ]
        return {
            "archive": {"name": path.name, "sha256": digest, "file_count": len(names),
                        "uncompressed_bytes": sum(x.file_size for x in archive.infolist()),
                        "run_date": run_date},
            "cohort": {
                "n": len(cohort), "groups": group_counts(r.get("DX_GROUP") for r in cohort),
                "age_years": summary(ages), "phenotype_fd_mm": summary(fds),
                "processed_age_years": summary(processed_ages), "processed_fd_mm": summary(processed_fds),
                "availability": available,
            },
            "processed_fMRI": {
                "n": len(processed), "groups": group_counts(r.get("group") for r in processed),
                "time_series_arrays": ts_count, "FC_matrices": fc_count,
                "timepoints": sorted({int(float(r["n_timepoints"])) for r in processed if number(r.get("n_timepoints")) is not None}),
                "ROI_counts": sorted({int(float(r["n_rois"])) for r in processed if number(r.get("n_rois")) is not None}),
                "mean_abs_offdiag_FC": summary([v for r in processed if (v := number(r.get("mean_abs_offdiag_fc"))) is not None]),
                "ASD_mean_FC_present": "FC_mean_ASD.csv" in names and "FC_mean_ASD.npy" in names,
            },
            "files": {
                "inventory_entries": len(inventory), "inventory_status": statuses,
                "T1_files_discovered_reported": int(t1_match.group(1)) if t1_match else None,
                "T1_QC_rows": len(t1_qc),
                "T1_QC_preview_images": sum(n.startswith("T1_QC/") and n.lower().endswith(".png") for n in names),
                "NIfTI_files": sum(n.lower().endswith((".nii", ".nii.gz")) for n in names),
                "python_sources_outside_cache": sum(n.endswith(".py") and not n.startswith("nilearn_cache/") for n in names),
                "notebooks": sum(n.endswith(".ipynb") for n in names),
                "environment_files": [n for n in ("requirements.txt", "pyproject.toml", "environment.yml", "conda.yml") if n in names],
                "cache_metadata_files": len(cache), "extraction_settings": extraction,
                "processing_errors_rows": len(read_rows(archive, "processing_errors.csv")),
            },
            "missing_expected_outputs": [n for n in expected if n not in names],
            "voxelwise_ReHo_files": sum("reho" in n.lower() for n in names),
            "voxelwise_fALFF_files": sum("falff" in n.lower() for n in names),
            "XAI_files": sum(any(k in n.lower() for k in ("shap", "integrated_gradients", "gradientshap", "deeplift")) for n in names),
            "ROAR_files": sum("roar" in n.lower() for n in names),
            "privacy_flags": {
                "participant_phenotype_files": any(n in names for n in (
                    "subject_file_matching.csv", "phenotype_subjects_missing_fMRI.csv", "phenotype_subjects_missing_T1.csv")),
                "subject_level_arrays": bool(ts_count or fc_count),
                "anatomical_preview_images": any(n.startswith("T1_QC/") and n.lower().endswith(".png") for n in names),
                "publish_archive_as_is": False,
            },
        }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    result = audit(args.archive)
    rendered = json.dumps(result, indent=2)
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(rendered, encoding="utf-8")
    print(rendered)


if __name__ == "__main__":
    main()
