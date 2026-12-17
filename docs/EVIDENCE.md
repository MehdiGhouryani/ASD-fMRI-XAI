# Evidence and revision registry

No full experimental result has been validated. Never fill metrics or claims with estimates.

## AUDIT-001 — supplied NYU results ZIP
- Source: user-provided ABIDE_NYU_results.zip (kept outside this public repository).
- SHA-256: 8bfee8b771285d2ef160fd2cfa0d7328082693cec92c7e24f2f42557c0d1a025
- Audit: reports/audits/preliminary_archive_audit.md and .json
- Result: six processed fMRI scans, all ASD; no control fMRI results; no ReHo/fALFF/SSAE/XAI/ROAR evidence.
- Scope: archive integrity and aggregate inventory only, not a scientific experiment.

## CI-001 — lightweight repository checks
- Commit: 6912cb3bd4747f08128a5f4af198fa9746581deb
- Workflow run: 50140747918
- Compile: passed
- Unit tests: 2 passed
- Scope: utility compilation and synthetic archive tests only; no fMRI analysis executed.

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

## Deliverable inventory
- Cohort flow and aggregate QC tables.
- Individual ReHo/fALFF NIfTI maps in Drive; group maps and corrected statistics.
- SSAE curves, out-of-fold metrics and predictions (individual records external).
- XAI maps and ROAR curves.
- New atlas maps and atlas-comparison/stability tables.
- ADOS analysis when supported; otherwise documented unavailability.
- Revised proposal and evidence-backed Chapters 3/4.
