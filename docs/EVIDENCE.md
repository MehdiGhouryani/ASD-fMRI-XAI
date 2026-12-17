# Evidence and revision registry

No full experimental result has been validated. Never fill metrics or claims with estimates.

## AUDIT-001 — supplied NYU results ZIP
- Source: user-provided ABIDE_NYU_results.zip (kept outside this public repository).
- SHA-256: 8bfee8b771285d2ef160fd2cfa0d7328082693cec92c7e24f2f42557c0d1a025
- Audit: reports/audits/preliminary_archive_audit.md and .json
- Result: six processed fMRI scans, all ASD; no control fMRI results; no ReHo/fALFF/SSAE/XAI/ROAR evidence.
- Scope: archive integrity and aggregate inventory only, not a scientific experiment.

## AUDIT-002 — full phenotype cohort metadata
- Source: supplied Pheno.csv; participant-level file remains outside this public repository.
- Audit utility: scripts/audit_phenotype.py; tests: tests/test_phenotype_audit.py.
- Aggregate report: reports/audits/phenotype_cohort_audit.md and .json.
- Result: 1,112 records (539 ASD, 573 controls). Age 7–64 plus FILE_ID present and FD <=0.2 gives 883 (408/475); omitting the age floor gives 884 (408/476), including one 6.47-year-old control.
- Scope: metadata cohort audit only; actual image presence, derivative provenance and BOLD QC remain unverified.

## CODE-001 — supplied t1.py static review
- Source: user-provided t1.py; kept outside this public repository.
- Review: docs/IMPLEMENTATION_REVIEW.md.
- Result: syntax errors and undefined report variables; NYU-only ROI/FC and exploratory Logistic Regression pipeline; no ReHo/fALFF/SSAE/XAI/ROAR.
- Scope: static source review; not a new experiment.

## CI-001 — lightweight repository checks
- Commit: 6912cb3bd4747f08128a5f4af198fa9746581deb
- Workflow run: 50140747918
- Compile: passed
- Unit tests: 2 passed
- Scope: prior utility compilation and synthetic archive tests only; no fMRI analysis executed.

## CI-002 — cohort audit and source review
- Commit: c20edc1f66eb7e4cef058e0af1756abba1337c75
- Workflow run: [50145962049](https://github.com/MehdiGhouryani/ASD-fMRI-XAI/actions/runs/50145962049)
- Compile: passed
- Unit-test step: passed
- Scope: repository utilities and synthetic tests only; no functional MRI analysis executed.

## SCOPE-001 — owner-directed revision
- Goal: align proposal to prior verified practical work; minimize reruns. This supersedes the previous full-method implementation plan.
- Evidence recovery and scope approval are active. Supervisor approval is not recorded.
- Report pp. 21–30 describes multisite Schaefer-200 homogeneity, FC, OLS, permutations, QC-FC and sensitivity work on a stated 193 children. Underlying tables and processed group counts have not been independently recovered; do not use as confirmed findings.
- Initial searches did not locate independent multisite tables. A subsequent source check corrected two transposed filenames: A_network_fc.csv and B_parcel_homogeneity.csv (report p. 27).
- Latest prior CI: 50147428600 (success), commit 6f0a96649893fe2c6dcd87b5b95c2f1ff985f263.

## RECOVERY-001 — multisite source check and retrieval
- Source: practical report pp. 2, 21, 25–29. Local WSL multisite Schaefer-200 and Colab NYU Schaefer-400 are separate runs.
- Report identifies demographics.csv, site_table.csv and A_network_fc.csv (28 tests), B_parcel_homogeneity.csv (200), C_global_measures.csv (2), D_edge_fc.csv (19,900), E_network_permutation.csv and F_qcfc.csv. These are reported filenames and design counts, not verified findings.
- Exact-name Library searches and connected Drive searches for ABIDE/Schaefer/statistical outputs returned no matching files. This does not establish absence from local WSL, unindexed archives or inaccessible folders.
- The source manifest and actual output tables remain necessary. See data/README.md for the recovery and validation checklist.
- CI for scope alignment commit 34ea1da8969afd281a14196b12aefe5c9d59cf75: [50148404024](https://github.com/MehdiGhouryani/ASD-fMRI-XAI/actions/runs/50148404024), success.
- No new experimental output or supervisor approval was obtained.

## TOOL-001 — multisite output intake
- Utility: scripts/audit_multisite_outputs.py; tests: tests/test_multisite_audit.py.
- Checks one directory for the eight report-named CSVs, expected design row counts, malformed/identical rows, recognized probability fields and file hashes.
- Optional explicit manifest mapping checks unique analyzed subjects, ASD/control counts, conflicts and single-group input; never exports subject identifiers.
- Synthetic fixtures are not real findings. No original multisite tables have been recovered, and scientific validation is pending.
- Prior CI for recovery documentation commit 6f9b7f80b385d6a156b1938e851dfc2d83308e10: 50148994557, success.

## AUDIT-003 — saved NYU output consistency
- Source: original ABIDE_NYU_results.zip, hash matches AUDIT-001. Direct inspection of overall_report.txt confirms classifier skipped, not merely absent from the archive.
- Recomputed all six saved Pearson matrices from their ROI arrays; maximum absolute discrepancy 0.0. Group-average NPY also matches arithmetic mean exactly.
- Descriptive aggregate mean absolute subject-edge r = 0.2471800578521679, across six ASD subjects and 79,800 unique edges per subject. No control group, significance or diagnostic performance result.
- Sample SD after z-scoring is approximately 1; do not interpret as independent physiological variability. No new imaging experiment or subject exclusion.
- Updated existing archive audit MD/JSON. CI for intake tool commit fbe6acd682aefb94aef2a744e07a4ddbfcce9896: [50149728171](https://github.com/MehdiGhouryani/ASD-fMRI-XAI/actions/runs/50149728171), success.

## Run evidence template
| Field | Required content |
|---|---|
| Run ID | Unique identifier |
| Requirements | Rxx identifiers |
| Code | Commit SHA, environment/package versions |
| Data | Source/derivative version, private cohort manifest hash, aggregate counts and QC rules |
| Configuration | Config hash, splits, seed(s), model/preprocessing parameters |
| Outputs | External paths/checksums; only approved aggregate artifacts in Git |
| Validation | Test/check outcome, actual metrics, uncertainties, failures and limitations |
| Status | planned / implemented / tested / executed / validated |

## Revision log template
| Requirement | Source section | Proposed correction | Approval state | Evidence ID |
|---|---|---|---|---|
| R01–R13 | See docs/REQUIREMENTS.md | Pending detailed review | Pending | None |

## Active deliverables
- Verified cohort and output summary, plus explicit missing-evidence list.
- Approval record and final section-by-section proposal revision map.
- Recovered and validated aggregate FC/homogeneity/statistical tables where available; no fabricated outputs.
- Revised proposal and evidence-consistent practical report after approval.
- Preserve prior audits. Original voxelwise/deep-learning/XAI/atlas requirements remain in docs/REQUIREMENTS.md as unresolved scope decisions.
