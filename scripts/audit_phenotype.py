#!/usr/bin/env python3
"""Aggregate-only audit of an ABIDE phenotype CSV."""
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


def audit(path):
    with path.open("r", encoding="utf-8-sig", newline="") as stream:
        rows = list(csv.DictReader(stream))

    ages = [numeric(row, "AGE_AT_SCAN") for row in rows]
    fds = [numeric(row, "func_mean_fd") for row in rows]

    masks = {
        "all": [True] * len(rows),
        "age_7_64": [age is not None and 7 <= age <= 64 for age in ages],
        "file_id_present": [file_id_available(row) for row in rows],
        "fd_le_0_2": [fd is not None and fd <= 0.2 for fd in fds],
        "age_7_64_file_id_fd_le_0_2": [
            age is not None and 7 <= age <= 64
            and file_id_available(row)
            and fd is not None and fd <= 0.2
            for row, age, fd in zip(rows, ages, fds)
        ],
        "file_id_fd_le_0_2_any_age": [
            file_id_available(row) and fd is not None and fd <= 0.2
            for row, fd in zip(rows, fds)
        ],
        "age_le_12_file_id_fd_le_0_2": [
            age is not None and age <= 12
            and file_id_available(row)
            and fd is not None and fd <= 0.2
            for row, age, fd in zip(rows, ages, fds)
        ],
    }

    subsets = {}
    for name, mask in masks.items():
        subset = [row for row, keep in zip(rows, mask) if keep]
        subsets[name] = {
            "n": len(subset),
            "groups": group_counts(subset),
            "age_years": numeric_summary([numeric(row, "AGE_AT_SCAN") for row in subset]),
        }

    qc = {}
    for column in ("qc_func_rater_2", "qc_func_rater_3"):
        qc[column] = dict(Counter(
            clean_text(row.get(column, "")).lower() or "missing"
            for row in rows
        ))

    clinical = {}
    for column in ("ADOS_TOTAL", "ADOS_GOTHAM_TOTAL", "ADOS_GOTHAM_SEVERITY"):
        by_group = Counter()
        for row in rows:
            value = numeric(row, column)
            if value is not None:
                by_group[group_name(row)] += 1
        clinical[column] = {
            key: by_group.get(key, 0) for key in ("ASD", "Control", "Unknown")
        }

    sites = {clean_text(row.get("SITE_ID", "")) for row in rows}
    return {
        "source_file": path.name,
        "rows": len(rows),
        "groups": group_counts(rows),
        "age_years": numeric_summary([numeric(row, "AGE_AT_SCAN") for row in rows]),
        "mean_framewise_displacement_mm": numeric_summary(fds),
        "distinct_site_labels": len({site for site in sites if site}),
        "selection_scenarios": subsets,
        "functional_qc_metadata": qc,
        "valid_clinical_score_counts": clinical,
        "interpretation_limits": [
            "FILE_ID presence is metadata only; it does not prove that the image file is downloaded, readable, or the intended derivative.",
            "A phenotype-table FD value does not replace image-level QC or verification of preprocessing provenance.",
            "ADOS variants/modules must not be pooled without a documented harmonization strategy.",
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
