# Evidence and revision registry

No verified experimental output has been registered. Never fill in metrics or claims with estimates or placeholders presented as results.

## Run evidence template
| Field | Required content |
|---|---|
| Run ID | Unique identifier |
| Requirements | Rxx identifiers |
| Code | Commit SHA, environment/package versions |
| Data | Source/derivative version, cohort manifest hash, aggregate counts and QC rules |
| Configuration | Config hash, splits, seed(s), model/preprocessing parameters |
| Outputs | External paths/checksums; only approved aggregate artifacts in Git |
| Validation | Test/check outcome, actual metrics, uncertainties, failures and limitations |
| Status | planned / implemented / tested / executed / validated |

## Revision log template
| Requirement | Source section | Proposed correction | Approval state | Evidence ID |
|---|---|---|---|---|
| R01–R13 | See requirements | Pending detailed review | Pending | None |

## Deliverable inventory
- Cohort flow and demographic/QC tables.
- Individual ReHo/fALFF NIfTI maps (external), group maps, corrected statistics and FC summaries.
- Fold assignments (external), SSAE training curves, out-of-fold metrics and predictions (individual records external).
- XAI importance maps and ROAR curves.
- New atlas label maps and atlas-comparison/stability tables.
- ADOS analysis when supported; otherwise documented missingness.
- Revised proposal and evidence-backed Chapters 3/4 (private documents kept externally).
