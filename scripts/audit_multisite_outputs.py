#!/usr/bin/env python3
"""Check recovered multisite CSVs without publishing subject records."""
import argparse
import csv
import hashlib
import json
import math
from collections import Counter
from pathlib import Path

TABLES = {
    "demographics.csv": None,
    "site_table.csv": None,
    "A_network_fc.csv": 28,
    "B_parcel_homogeneity.csv": 200,
    "C_global_measures.csv": 2,
    "D_edge_fc.csv": 19900,
    "E_network_permutation.csv": 28,
    "F_qcfc.csv": 19900,
}
P_FIELDS = {
    "p", "pval", "p_value", "pvalue", "p_raw", "p_unc", "p_uncorrected",
    "q", "q_value", "q_fdr", "p_fdr", "p_adj", "p_adjusted", "p_fwer_maxt",
}
MISSING = {"", "na", "nan", "none", "null"}


def read_csv(path):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.reader(stream, strict=True)
        header = next(reader, [])
        rows = [row for row in reader if row]
    header = [x.strip() for x in header]
    return header, rows


def sha256(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def check_table(path, expected):
    if not path.is_file():
        return {"status": "missing", "expected_rows": expected}
    try:
        header, rows = read_csv(path)
        keys = [x.lower() for x in header]
        issues = []
        if not header or any(not x for x in header):
            issues.append("empty_header")
        if len(set(keys)) != len(keys):
            issues.append("duplicate_headers")
        if not rows:
            issues.append("empty_table")
        malformed = sum(len(row) != len(header) for row in rows)
        if malformed:
            issues.append("malformed_rows")
        if expected is not None and len(rows) != expected:
            issues.append("row_count_differs_from_report")
        duplicates = len(rows) - len(set(map(tuple, rows)))
        if duplicates:
            issues.append("identical_rows")
        p_checks = {}
        for i, key in enumerate(keys):
            if key not in P_FIELDS:
                continue
            missing = invalid = valid = 0
            for row in rows:
                if len(row) != len(header):
                    continue
                value = row[i].strip().lower()
                if value in MISSING:
                    missing += 1
                    continue
                try:
                    p = float(value)
                    if not math.isfinite(p) or not 0 <= p <= 1:
                        raise ValueError
                    valid += 1
                except ValueError:
                    invalid += 1
            p_checks[key] = {"valid": valid, "missing": missing, "invalid": invalid}
            if missing or invalid:
                issues.append("incomplete_or_invalid_probability")
        if expected is not None and not p_checks:
            issues.append("probability_column_unrecognized_review_schema")
        return {
            "status": "review_required" if issues else "structurally_checked",
            "expected_rows": expected, "rows": len(rows),
            "columns": len(header), "malformed_rows": malformed,
            "identical_rows": duplicates, "probability_checks": p_checks,
            "issues": sorted(set(issues)), "sha256": sha256(path),
        }
    except (OSError, UnicodeError, csv.Error):
        return {"status": "unreadable", "expected_rows": expected}


def check_manifest(path, id_col, group_col, asd_label, control_label):
    if not path.is_file():
        return {"status": "missing"}
    try:
        header, rows = read_csv(path)
        if (len(set(header)) != len(header) or id_col == group_col
                or id_col not in header or group_col not in header
                or asd_label == control_label or not asd_label or not control_label):
            return {"status": "invalid_schema_or_mapping"}
        i, j = header.index(id_col), header.index(group_col)
        subjects = {}
        malformed = missing_id = duplicates = conflicts = 0
        for row in rows:
            if len(row) != len(header):
                malformed += 1
                continue
            sid, label = row[i].strip(), row[j].strip()
            if not sid or sid.lower() in MISSING:
                missing_id += 1
                continue
            group = ("ASD" if label == asd_label else
                     "Control" if label == control_label else "Unknown")
            if sid in subjects:
                duplicates += 1
                if subjects[sid] != group:
                    conflicts += 1
                continue
            subjects[sid] = group
        counts = Counter(subjects.values())
        groups = {k: counts[k] for k in ("ASD", "Control", "Unknown")}
        issues = bool(malformed or missing_id or duplicates or conflicts
                      or groups["Unknown"] or not groups["ASD"] or not groups["Control"])
        return {
            "status": "review_required" if issues else "structurally_checked",
            "rows": len(rows), "unique_subjects": len(subjects), "groups": groups,
            "duplicate_subject_rows": duplicates, "conflicting_group_rows": conflicts,
            "missing_id_rows": missing_id, "malformed_rows": malformed,
            "matches_reported_n193": len(subjects) == 193,
            "sha256": sha256(path),
        }
    except (OSError, UnicodeError, csv.Error):
        return {"status": "unreadable"}


def audit(root, manifest=None, mapping=None):
    if not root.is_dir():
        raise ValueError("Provide one existing run directory.")
    tables = {name: check_table(root / name, n) for name, n in TABLES.items()}
    cohort = check_manifest(manifest, *mapping) if manifest else {"status": "not_supplied"}
    return {
        "scope": "structural checks only; one run directory",
        "tables": tables,
        "analyzed_cohort_manifest": cohort,
        "missing_tables": sum(x["status"] == "missing" for x in tables.values()),
        "scientific_validation": "pending_manual_review",
        "limitations": [
            "Expected rows are reported design counts, not measured outcomes.",
            "Different schemas, missing tests and multiple testing families need manual review.",
            "Manifest must contain only analyzed subjects; unique identifiers do not verify scans.",
            "No group inference, accuracy or significance is certified by this audit.",
        ],
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("run_directory", type=Path)
    parser.add_argument("--manifest", type=Path)
    parser.add_argument("--id-column")
    parser.add_argument("--group-column")
    parser.add_argument("--asd-label")
    parser.add_argument("--control-label")
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    mapping = (args.id_column, args.group_column, args.asd_label, args.control_label)
    if args.manifest and not all(mapping):
        parser.error("Manifest requires explicit ID/group columns and both label values.")
    try:
        result = audit(args.run_directory, args.manifest, mapping)
    except ValueError as exc:
        parser.error(str(exc))
    rendered = json.dumps(result, indent=2, allow_nan=False)
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(rendered + "\n", encoding="utf-8")
    print(rendered)


if __name__ == "__main__":
    main()
