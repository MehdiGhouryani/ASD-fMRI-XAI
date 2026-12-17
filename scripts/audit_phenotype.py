#!/usr/bin/env python3
"""Aggregate-only audit of ABIDE phenotype metadata."""
import argparse
import csv
import json
import statistics
from collections import Counter
from pathlib import Path

MISSING = {"", "na", "nan", "none", "null", "-999", "-9999"}


def clean_text(value):
    return str(value or "").strip()


def numeric(row, key):
    raw = clean_text(row.get(key, ""))
    if raw.lower() in MISSING:
        return None
    try:
        value = float(raw)
    except ValueError:
        return None
    return None if value <= -999 else value


def group_name(row):
    value = clean_text(row.get("DX_GROUP", ""))
    if value == "1":
        return "ASD"
    if value == "2":
        return "Control"
    return "Unknown"


def group_counts(rows):
    counts = Counter(group_name(row) for row in rows)
    return {key: counts.get(key, 0) for key in ("ASD", "Control", "Unknown")}


def numeric_summary(values):
    values = [value for value in values if value is not None]
    if not values:
        return None
    return {
        "n": len(values),
        "min": round(min(values), 4),
        "median": round(statistics.median(values), 4),
        "max": round(max(values), 4),
    }


def file_id_available(row):
    return clean_text(row.get("FILE_ID", "")).lower() not in MISSING | {"no_filename"}


def rater_ok(row, column):
    return clean_text(row.get(column, "")).lower() == "ok"


def summarize_subset(rows):
    return {
        "n": len(rows),
        "groups": group_counts(rows),
        "age_years": numeric_summary([numeric(row, "AGE_AT_SCAN") for row in rows]),
    }


def clinical_counts(rows, columns, reliable_only=False):
    result = {}
    for column in columns:
        selected = []
        for row in rows:
            if numeric(row, column) is None:
                continue
            if reliable_only and numeric(row, "ADOS_RSRCH_RELIABLE") != 1:
                continue
            selected.append(row)
        modules = Counter(
            clean_text(row.get("ADOS_MODULE", "")).lower() or "missing"
            for row in selected
        )
        result[column] = {
            "groups": group_counts(selected),
            "modules": dict(modules),
        }
    return result


def audit(path):
    with path.open("r", encoding="utf-8-sig", newline="") as stream:
        rows = list(csv.DictReader(stream))

    ages = [numeric(row, "AGE_AT_SCAN") for row in rows]
    fds = [numeric(row, "func_mean_fd") for row in rows]
    age12 = [age is not None and age <= 12 for age in ages]
    file_present = [file_id_available(row) for row in rows]
    fd_ok = [fd is not None and fd <= 0.2 for fd in fds]
    child_base = [
        age and has_file and has_fd
        for age, has_file, has_fd in zip(age12, file_present, fd_ok)
    ]
    r2 = [rater_ok(row, "qc_func_rater_2") for row in rows]
    r3 = [rater_ok(row, "qc_func_rater_3") for row in rows]

    masks = {
        "all": [True] * len(rows),
        "age_7_64": [age is not None and 7 <= age <= 64 for age in ages],
        "file_id_present": file_present,
        "fd_le_0_2": fd_ok,
        "age_7_64_file_id_fd_le_0_2": [
            age is not None and 7 <= age <= 64 and has_file and has_fd
            for age, has_file, has_fd in zip(ages, file_present, fd_ok)
        ],
        "file_id_fd_le_0_2_any_age": [
            has_file and has_fd for has_file, has_fd in zip(file_present, fd_ok)
        ],
        "age_le_12": age12,
        "age_le_12_file_id_fd_le_0_2": child_base,
        "age_le_12_file_id_fd_le_0_2_rater2_ok": [
            base and ok for base, ok in zip(child_base, r2)
        ],
        "age_le_12_file_id_fd_le_0_2_rater3_ok": [
            base and ok for base, ok in zip(child_base, r3)
        ],
        "age_le_12_file_id_fd_le_0_2_both_raters_ok": [
            base and ok2 and ok3 for base, ok2, ok3 in zip(child_base, r2, r3)
        ],
    }

    subsets = {}
    for name, mask in masks.items():
        subset = [row for row, keep in zip(rows, mask) if keep]
        subsets[name] = summarize_subset(subset)

    qc = {}
    for column in ("qc_func_rater_2", "qc_func_rater_3"):
        qc[column] = dict(Counter(
            clean_text(row.get(column, "")).lower() or "missing"
            for row in rows
        ))

    child_rows = [row for row, keep in zip(rows, child_base) if keep]
    score_columns = ("ADOS_TOTAL", "ADOS_GOTHAM_TOTAL", "ADOS_GOTHAM_SEVERITY")
    clinical = {
        "all_records": clinical_counts(rows, score_columns),
        "child_candidate_reliable_only": clinical_counts(
            child_rows, score_columns, reliable_only=True
        ),
    }

    columns = set(rows[0].keys()) if rows else set()
    quality_flag_present = any(key.strip().lower() == "quality_checked" for key in columns)
    child_qc = {
        name: subsets[name]["n"]
        for name in (
            "age_le_12_file_id_fd_le_0_2",
            "age_le_12_file_id_fd_le_0_2_rater2_ok",
            "age_le_12_file_id_fd_le_0_2_rater3_ok",
            "age_le_12_file_id_fd_le_0_2_both_raters_ok",
        )
    }

    sites = {clean_text(row.get("SITE_ID", "")) for row in rows}
    return {
        "source_file": path.name,
        "rows": len(rows),
        "groups": group_counts(rows),
        "age_years": numeric_summary(ages),
        "mean_framewise_displacement_mm": numeric_summary(fds),
        "distinct_site_labels": len({site for site in sites if site}),
        "selection_scenarios": subsets,
        "functional_qc_metadata": qc,
        "reported_193_child_cohort_reconciliation": {
            "report_claimed_n": 193,
            "simple_documented_filters_n": child_qc["age_le_12_file_id_fd_le_0_2"],
            "qc_variants_n": child_qc,
            "quality_checked_column_present": quality_flag_present,
            "exact_193_reproduced": child_qc["age_le_12_file_id_fd_le_0_2"] == 193,
            "interpretation": "PCP quality_checked=True is not an explicit field in this CSV; rater columns do not reproduce the reported N=193.",
        },
        "clinical_score_availability": clinical,
        "interpretation_limits": [
            "FILE_ID presence is metadata only; it does not prove that the image file is downloaded, readable, or the intended derivative.",
            "Phenotype QC ratings are not interchangeable with PCP quality_checked=True or image-level BOLD QC.",
            "The 193-person cohort is report-reported; its exact processed-subject manifest and ASD/control split are unavailable.",
            "ADOS modules and scoring variants must not be pooled without a documented harmonization strategy.",
            "This audit emits aggregate counts only and does not export participant identifiers or rows.",
        ],
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("phenotype_csv", type=Path)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    result = audit(args.phenotype_csv)
    rendered = json.dumps(result, indent=2)
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(rendered + "\n", encoding="utf-8")
    print(rendered)


if __name__ == "__main__":
    main()
