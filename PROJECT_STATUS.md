# Project status

Updated: 2026-12-17

**P0 — In progress.** Proposal, current report, source script and phenotype metadata have been reviewed. The cohort discrepancy and script execution blockers are documented. No new scientific experiment has been run.

| Phase | State |
|---|---|
| P0 — Proposal/source reconciliation | In progress; cohort decision pending |
| P1 — Full cohort and data audit | Blocked on accessible extracted data and functional BOLD inventory |
| P2 — Voxel and connectivity analysis | Not started |
| P3 — SSAE and evaluation | Not started |
| P4 — XAI and ROAR | Not started |
| P5 — Functional atlas and validation | Not started |
| P6 — Revised proposal and evidence-backed report | Not started |

## Cohort audit findings
- Pheno.csv: 1,112 records (539 ASD, 573 controls), age 6.47–64, 20 SITE_ID labels.
- Age 7–64 + FILE_ID present + mean FD <=0.2 gives 883 (408 ASD, 475 controls).
- FILE_ID present + mean FD <=0.2 without an age floor gives 884 (408 ASD, 476 controls). The extra record is a control aged 6.47; the proposal states a minimum age of 7.
- The 193-person child cohort in the report is not reproduced by simple age <=12, filename-present and FD <=0.2 filters on Pheno.csv; those filters give 234. PCP quality_checked settings or the original inclusion manifest are needed to reproduce 193.
- phenotypic_youth.csv: 770 (380 ASD, 390 controls); phenotypic_NYU.csv: 135 (61 ASD, 74 controls). The NYU cohort is single-site.
- ADOS fields exist, but instrument/module variants need harmonization before association analysis.

Full aggregate audit: reports/audits/phenotype_cohort_audit.md and .json.

## Source-code review
- The supplied t1.py is syntactically invalid: an empty except body and an unterminated atlas warning string.
- It also references undefined report/report_text variables and does not initialize the results directory before early writes.
- Its scope is NYU-only; it performs T1 QC, Schaefer-400 ROI extraction, Pearson FC and exploratory Logistic Regression.
- It does not implement ReHo, fALFF, SSAE + Softmax, XAI, ROAR or XAI-guided parcellation.
- It does not supply TR, temporal filters, motion/confound regressors or sample masks in the extraction step.
- Static review: docs/IMPLEMENTATION_REVIEW.md.

## Previous NYU ZIP audit
- Archive run date: 2026-10-29; 86 files; 57,068,765 uncompressed bytes.
- NYU phenotype table: 135 records (61 ASD, 74 controls); age range 6.47–17.88.
- 125 inventory paths: 119 marked MISSING and 6 FOUND_BY_FILENAME.
- Only 6 fMRI scans were processed, all ASD and zero controls; 5 also had a matched T1.
- The 6 ROI time-series arrays are 176 × 400; 6 FC matrices are 400 × 400.
- No ReHo, fALFF, SSAE, XAI or ROAR outputs are present.

## Dataset access
The shared abide_t1.zip was identified as a 926,821,217-byte ZIP, but its contents were not inspected because the current Drive file reader has a 256 MiB per-file limit. The current report describes raw T1 separately from the functional BOLD dataset. P1 therefore requires an extracted folder listing and the functional BOLD folder/derivatives; a T1 archive alone cannot support ReHo or fALFF.

## Next gate
1. Confirm full multi-site cohort versus child-only cohort, and resolve the 884/883 age discrepancy.
2. Share an extracted, browsable Drive folder and the BOLD derivative directory, including metadata/manifest.
3. Reconstruct the participant flow from actual 4D BOLD files, then lock the cohort before any model training.

## Engineering checks
- All three recorded lightweight CI runs passed: 50140747918, 50140926861 and 50145962049.
- Latest validated code commit: `c20edc1f66eb7e4cef058e0af1756abba1337c75`; [CI run](https://github.com/MehdiGhouryani/ASD-fMRI-XAI/actions/runs/50145962049) confirms compilation and unit-test steps passed.
- Work exclusively on `main`; no separate development branch or pull request.
- CI validates utilities and synthetic tests, not scientific results.

## Completion rule
A phase passes only when its acceptance criteria in ROADMAP.md are met and evidence is recorded. Do not equate committed code or draft text with completed experiments.
