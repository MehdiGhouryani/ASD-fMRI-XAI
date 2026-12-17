# Project status

Updated: 2026-12-18

**P1 — Evidence review complete; proposal scope decision ready.** All files supplied in this conversation have been reviewed. The user has no additional source files or local WSL outputs available; no further file retrieval is assumed.

| Phase | State |
|---|---|
| P0 — Review of supplied proposal, report, code, phenotype and ZIP | Complete |
| P1 — Evidence reconciliation and proposal scope recommendation | Complete with explicit limitations |
| P2 — Validate report-only multi-site tables | Not possible from supplied files; no new run authorized |
| P3 — Rewrite proposal | Ready after owner approval of reduced scope |
| P4 — Final supervisor-aligned cross-check | Pending |

## Core conclusion
- The practical report describes a WSL multi-site Schaefer-200/Yeo-7 analysis on 193 children under 12, but the exact ASD/control split, analyzed-subject manifest and A–F tables are absent. Treat these methods/results as report-only, not independently validated.
- The separate NYU ZIP verifies only 6 processed fMRI cases (6 ASD, 0 controls), 6 time-series arrays (176×400) and 6 raw Pearson FC matrices (400×400). overall_report.txt explicitly confirms classification was skipped.
- Do not combine the two runs or claim group effects from the NYU ZIP.
- Full Pheno.csv: 1,112 (539/573). Age 7–64 + FILE_ID + FD<=0.2 gives 883 (408/475); omitting the age floor gives 884 (408/476). The reported 193-child cohort is not reproduced: age<=12 + FILE_ID + FD<=0.2 gives 234 (110/124); rater-OK variants give 217, 233 or 216. quality_checked=True is not an explicit CSV column.
- Candidate scope: multi-site cortical FC and parcel homogeneity using Schaefer-200/Yeo-7. Removal of ReHo/fALFF, SSAE, XAI, ROAR, learned parcellation and atlas comparisons requires supervisor approval.
- The exact 193-person group split and multi-site numeric results cannot be supplied from the current evidence. No counts, p-values or effects will be invented.

## Recommended next step
Prepare the proposal draft around the report-described multi-site Schaefer-200 work, with N=193 clearly labeled as report-reported and the group split disclosed as unavailable. Keep NYU as a separate technical pilot. If exact group counts and independently verified group statistics are mandatory, the supplied package is insufficient and the proposal must state that limitation.

## Engineering
- Work exclusively on main.
- The aggregate phenotype audit includes child-age and rater-QC scenarios; synthetic tests cover those paths.
- Latest GitHub Actions run [50159714586](https://github.com/MehdiGhouryani/ASD-fMRI-XAI/actions/runs/50159714586): compile passed; 10 unit tests passed.
- CI validates code and documentation only, not neuroimaging results.
