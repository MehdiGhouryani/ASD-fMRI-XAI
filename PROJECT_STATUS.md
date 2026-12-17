# Project status

Updated: 2026-12-17

**P1 — Evidence recovery and scope approval.** Owner directed a narrower, evidence-first proposal revision. The original full implementation roadmap is superseded, not erased from Git history.

| Phase | State |
|---|---|
| P0 — Source audit and discrepancy map | Complete for accessible materials; incomplete source evidence recorded |
| P1 — Recover evidence and confirm scope | Active; missing multisite outputs and supervisor approval |
| P2 — Validate retained results / essential corrections | Not started; no new run authorized |
| P3 — Rewrite proposal | Pending evidence and scope approval |
| P4 — Final cross-check and handoff | Pending |

## Verified evidence
- Full phenotype: 1,112 records (539 ASD, 573 controls). Filename metadata and FD <=0.2 yield 884 (408/476), or 883 (408/475) with strict age 7–64; neither count proves actual processed scans.
- NYU phenotype: 135 (61/74); archive contains 6 processed fMRI subjects (6/0), 6 time-series arrays (176 x 400), 6 raw Pearson FC matrices (400 x 400), and an ASD mean FC matrix.
- T1 availability/QC: 63 matched rows (33/30); this is not functional imaging evidence.
- NYU archive contains no control FC, group-difference tables or classifier metrics. Logistic Regression is present in the supplied script but execution is not established; supplied script has syntax/runtime defects. ReHo, fALFF, SSAE, XAI, ROAR and newly learned atlas maps are unsupported.
- Report-only multisite child cohort: N=193, group counts not verified. Age <=12 + FILE_ID + FD <=0.2 yields 234 in metadata; additional selection is not reproduced. Schaefer-200 analyses, OLS, permutation and QC-FC are described in the report but independent outputs remain unavailable. A report-only figure of about 69% QC-FC edges at raw p<0.05 is not accepted as a validated result.
- See existing audit reports and docs/IMPLEMENTATION_REVIEW.md.

## Active blockers
1. Recover original Schaefer-200 cohort manifest, output tables and run configuration from the earlier multisite analysis; title-only file search found none of the five named tables in accessible indexed files. This is not proof they do not exist.
2. The supplied Drive archive is named abide_t1.zip (~927 MB); contents remain uninspected because of the 256 MiB reader limit. It does not establish access to functional BOLD. Raw scans are only needed if evidence cannot be recovered or reproduced.
3. Supervisor must approve removing the original XAI/voxelwise/SSAE/re-parcellation objectives and changing title/hypotheses. Owner's continuation authorizes planning, not supervisor approval.

## Next action
Request the small original tables and matching cohort manifest listed in data/README.md, validate group counts and outputs, then choose the comparative or descriptive proposal route. No new fMRI analysis or final proposal text is produced yet.

## Engineering
- main only.
- Latest verified CI before this documentation change: 50147428600, success, commit 6f0a96649893fe2c6dcd87b5b95c2f1ff985f263.
- CI tests utilities, not scientific outcomes.
