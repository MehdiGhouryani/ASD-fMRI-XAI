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
