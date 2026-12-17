# Project status

Updated: 2026-12-17

**P1 — Evidence recovery and scope approval.** Owner directed a narrower, evidence-first proposal revision. The original full implementation roadmap is superseded, not erased from Git history.

| Phase | State |
|---|---|
| P0 — Source audit and discrepancy map | Complete for accessible materials; incomplete source evidence recorded |
| P1 — Recover evidence and confirm scope | Active; missing multisite outputs and supervisor approval |
| P2 — Validate retained results / essential corrections | Partial saved-array integrity check only; multisite gate pending; no new imaging run authorized |
| P3 — Rewrite proposal | Pending evidence and scope approval |
| P4 — Final cross-check and handoff | Pending |

## Verified evidence
- Full phenotype: 1,112 records (539 ASD, 573 controls). Filename metadata and FD <=0.2 yield 884 (408/476), or 883 (408/475) with strict age 7–64; neither count proves actual processed scans.
- NYU phenotype: 135 (61/74); archive contains 6 processed fMRI subjects (6/0), 6 time-series arrays (176 x 400), 6 raw Pearson FC matrices (400 x 400), and an ASD mean FC matrix.
- T1 availability/QC: 63 matched rows (33/30); this is not functional imaging evidence.
- NYU archive contains no control FC, group-difference tables or classifier metrics. Logistic Regression is present in the supplied script, but overall_report.txt explicitly confirms classification was skipped in this NYU run; supplied script has syntax/runtime defects. ReHo, fALFF, SSAE, XAI, ROAR and newly learned atlas maps are unsupported.
- Report-only multisite child cohort: N=193, group counts not verified. Age <=12 + FILE_ID + FD <=0.2 yields 234 in metadata; additional selection is not reproduced. Schaefer-200 analyses, OLS, permutation and QC-FC are described in the report but independent outputs remain unavailable. A report-only figure of about 69% QC-FC edges at raw p<0.05 is not accepted as a validated result.
- Saved-array recheck: all six Pearson FC matrices exactly reproduced from stored time series; mean absolute r across subject edges 0.247180, 79,800 unique edges per subject. Standardized temporal SD is not an independent physiological result. See existing audit reports and docs/IMPLEMENTATION_REVIEW.md.

## Active blockers
1. Recover original local WSL Schaefer-200 cohort manifest, output tables and run configuration. Exact report filenames are corrected in data/README.md (A_network_fc.csv and B_parcel_homogeneity.csv). Searches of accessible Library and connected Drive did not locate the target outputs; shared folders, unindexed archives and local WSL files may still contain them.
2. The supplied Drive archive is named abide_t1.zip (~927 MB); contents remain uninspected because of the 256 MiB reader limit. It does not establish access to functional BOLD. Raw scans are only needed if evidence cannot be recovered or reproduced.
3. Supervisor must approve removing the original XAI/voxelwise/SSAE/re-parcellation objectives and changing title/hypotheses. Owner's continuation authorizes planning, not supervisor approval.

## Next action
Recover demographics.csv, site_table.csv and the exact analyzed-cohort manifest first, then A–F tables and original code/configuration from WSL. The recovery command and validation checks are in data/README.md. Validate group counts and outputs, then choose the comparative or descriptive proposal route. No new fMRI analysis or final proposal text is produced yet.

## Engineering
- Added `scripts/audit_multisite_outputs.py` and five synthetic tests to prepare evidence intake; no recovered multisite data were processed. Check counts are report-derived expectations, not findings.
- main only.
- Latest verified CI before this change: 50149728171, success, commit fbe6acd682aefb94aef2a744e07a4ddbfcce9896.
- CI tests utilities, not scientific outcomes.
