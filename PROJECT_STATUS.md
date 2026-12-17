# Project status

Updated: 2026-12-17

**P0 — In progress.** Repository foundation and preliminary audit of the supplied results ZIP are complete. No new scientific experiment has been run.

| Phase | State |
|---|---|
| P0 — Proposal/source reconciliation | In progress |
| P1 — Full cohort and data audit | Waiting for Drive dataset link and current source script |
| P2 — Voxel and connectivity analysis | Not started |
| P3 — SSAE and evaluation | Not started |
| P4 — XAI and ROAR | Not started |
| P5 — Functional atlas and validation | Not started |
| P6 — Revised proposal and evidence-backed report | Not started |

## Verified from ABIDE_NYU_results.zip
- Archive run date: 2026-10-29; 86 files; 57,068,765 uncompressed bytes.
- NYU phenotype table: 135 records (61 ASD, 74 controls); age range 6.47–17.88.
- 125 inventory paths: 119 marked MISSING and 6 FOUND_BY_FILENAME.
- Only 6 fMRI scans were processed, all ASD and zero controls; 5 also had a matched T1.
- The 6 ROI time-series arrays are 176 × 400; 6 FC matrices are 400 × 400.
- T1 QC summary has 63 rows and 30 preview images. T1 QC is not fMRI QC.
- No ReHo, fALFF, SSAE, XAI or ROAR outputs are present. No control-group FC, group-difference statistics or classifier results are included.
- The ZIP contains no runnable source script or environment manifest. Cached extraction metadata shows no confounds/sample mask supplied and no TR or temporal filter parameters at the extraction stage.
- One processed scan has unusually high mean absolute off-diagonal FC and should be reviewed, not automatically excluded.

## Engineering checks
- Lightweight GitHub Actions run 50140747918: passed.
- Python compilation: passed.
- Archive audit utility unit tests: 2 passed.

Full aggregate findings and archive hash: reports/audits/preliminary_archive_audit.md.

## Current blockers
- The NYU pilot is not the planned full multi-site ABIDE-I cohort. Cohort target and age criteria must be fixed before rewriting sample-size claims.
- The six available fMRI files were found by filename, not their expected inventory paths; exact derivative provenance is unverified.
- Need a valid non-band-pass BOLD derivative for fALFF, plus verified TR, motion/confound handling and spatial reference.
- The archive does not include the current execution script. Code-level review requires that script or notebook.
- Resolve whether LIME remains required in addition to the four XAI methods requested in the review.

## Next action
Inspect the full Drive dataset and current source script, reproduce the cohort flow and verify both ASD and control scans before the main analysis.

## Completion rule
A phase passes only when its acceptance criteria in ROADMAP.md are met and evidence is recorded. Do not equate committed code or draft text with completed experiments.
