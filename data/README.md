# Data and evidence intake

## Priority: recover existing multisite analysis
The practical report distinguishes two runs: local WSL multisite Schaefer-200 (reported N=193 children) and Colab NYU Schaefer-400 (verified ZIP: 6 ASD, 0 controls). Do not combine them.

Recover the original WSL outputs, starting with the smallest files:

| Priority | Filename in practical report | Purpose |
|---|---|---|
| 1 | demographics.csv | Demographic group summary |
| 1 | site_table.csv | Site-by-group distribution |
| 1 | Original analyzed-subject manifest (filename unknown) | Exact included participants, ASD/control counts, QC, exclusions and matching run |
| 2 | A_network_fc.csv | 28 within/between-network tests |
| 2 | B_parcel_homogeneity.csv | 200 parcel tests |
| 2 | C_global_measures.csv | 2 global measures |
| 2 | D_edge_fc.csv | 19,900 unique edges |
| 2 | E_network_permutation.csv | Reported within-site permutation/max-T analysis |
| 2 | F_qcfc.csv | Reported motion-connectivity association |
| 3 | Original multisite source/notebook, logs, configuration and subject-level features | Reproducibility and statistical validation |
| 3 | GSR/FD sensitivity outputs | Verify separately; report mentions abide_schaefer_gsr and stats_final_fd0.15 |

Source: practical report pp. 25–29. Expected test counts are design counts, not counts of significant findings. The earlier recovery list transposed the A/B filenames; the table above uses the exact names from p. 27. The existence of the listed outputs is not established.

### Locate locally (WSL)
Search the original analysis directory first; substitute its actual path for PROJECT_ROOT.

```bash
find PROJECT_ROOT -type f \( -iname 'demographics.csv' -o -iname 'site_table.csv' -o -iname '*network_fc.csv' -o -iname '*parcel_homogeneity.csv' -o -iname 'C_global_measures.csv' -o -iname 'D_edge_fc.csv' -o -iname 'E_network_permutation.csv' -o -iname 'F_qcfc.csv' \) -print
```

If the directory is unknown, search the home directory and the relevant mounted Windows project directory. Keep full local paths private. Send the original small files and manifest privately; do not rename, regenerate or merge outputs before audit.

### Validation gate
- Match the cohort and derivative to the exact run, distinguish unique subjects from rows, and reconcile counts by group and site.
- Check feature/test identifiers, duplicates, missing values, expected coverage, effect estimates, raw and adjusted p-values, and correction families. Investigate deviations rather than forcing counts.
- Confirm atlas, preprocessing, confounds, model specification, code and run provenance. Treat table-only findings as provisional until their analysis can be checked.
- The NYU archive cannot establish multisite outcomes. A report-only claim is not an independent result.

## Already available
Full phenotype and NYU/youth metadata, supplied t1.py, and NYU result ZIP have been audited. They do not prove a 193-child processed cohort. The shared abide_t1.zip (~927 MB) was identified but contents were not inspected (reader limit 256 MiB). Its name suggests structural imaging; verify rather than infer contents.

## If essential rerun is approved
Provide accessible 4D BOLD derivatives and provenance, matching phenotype, motion/QC, TR, spatial reference and atlas version. T1 alone is insufficient. Prefer existing outputs and request raw images only when necessary.

## Storage
Keep participant-level records, raw scans, subject-linked arrays and private documents in authorized Drive storage. GitHub stores code, tests, aggregate non-identifying evidence and approved reports. Do not publish raw clinical data or private sharing links.

Use `python scripts/audit_phenotype.py /path/to/Pheno.csv` for aggregate metadata counts; this is not a physical-scan audit.

## Run the structural audit

After recovering the original CSVs in a single run directory (do not mix runs):

```bash
python scripts/audit_multisite_outputs.py /path/to/one_run --output private/multisite_audit.json
```

To count the analyzed cohort, supply its private manifest and explicit column/label mapping. For example, only if the manifest really uses SUB_ID, DX_GROUP and codes 1=ASD, 2=Control:

```bash
python scripts/audit_multisite_outputs.py /path/to/one_run --manifest /path/to/cohort.csv --id-column SUB_ID --group-column DX_GROUP --asd-label 1 --control-label 2 --output private/multisite_audit.json
```

The audit records hashes, coverage and potential structural issues, not individual rows or significance. It does not certify methods, data provenance, or validity of the reported 193-child cohort. A different schema needs manual review. Five synthetic tests cover missing tables, probability checks, row counts, duplicates/conflicts and single-group data.
