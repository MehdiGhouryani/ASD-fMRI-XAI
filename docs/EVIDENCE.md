# Evidence and revision registry

No multi-site group result is independently validated. Never fill metrics or claims with estimates.

## AUDIT-001 — supplied NYU results ZIP
- Source: user-provided ABIDE_NYU_results.zip.
- SHA-256: 8bfee8b771285d2ef160fd2cfa0d7328082693cec92c7e24f2f42557c0d1a025
- Audit: reports/audits/preliminary_archive_audit.md and .json
- Result: 6 processed fMRI cases (6 ASD, 0 controls); 6 time series (176×400); 6 raw Pearson FC matrices (400×400); ASD mean FC only.
- overall_report.txt explicitly says classification skipped. No ReHo/fALFF/SSAE/XAI/ROAR or group comparison output.
- Scope: integrity/descriptive audit only, not a clinical or between-group result.

## AUDIT-002 — phenotype metadata and cohort reconciliation
- Source: supplied Pheno.csv and duplicate Phenotypic_V1_0b_preprocessed1.csv.
- Audit utility: scripts/audit_phenotype.py; tests: tests/test_phenotype_audit.py.
- Report: reports/audits/phenotype_cohort_audit.md and .json.
- Full metadata: 1,112 (539 ASD, 573 controls). Age 7–64 + FILE_ID + FD<=0.2 gives 883 (408/475); without age floor gives 884 (408/476).
- Child candidate: age<=12 + FILE_ID + FD<=0.2 gives 234 (110/124); rater-OK variants give 217, 233 or 216. The report's PCP quality_checked flag is not an explicit CSV column.
- The report's 193-child cohort and its group split cannot be reproduced from supplied files.

## CODE-001 — supplied t1.py
- Static review: docs/IMPLEMENTATION_REVIEW.md.
- Syntax errors (empty except and unterminated f-string), undefined report_text, missing results-directory initialization.
- NYU Schaefer-400 FC pipeline; raw Pearson; Logistic Regression coded but skipped in the actual run.
- No ReHo/fALFF/SSAE/XAI/ROAR/new atlas.
- ZIP may come from another notebook/script version; exact source provenance is not established.

## REPORT-001 — WSL multi-site analysis (report-only)
- Source: practical report pp. 2, 5–7, 21–29.
- Describes N=193 children under 12, Schaefer-200/Yeo-7, parcel homogeneity, FC/Fisher-Z, 28 network measures, OLS, FDR, 5,000 within-site permutations, QC-FC and sensitivity.
- Cohort manifest, exact ASD/control split, source code and A–F output tables are not in the supplied package.
- All methods and numerical claims remain report-only pending independent artifacts.

## SCOPE-001 — evidence-first proposal revision
- Candidate focus: multisite cortical FC and parcel homogeneity using Schaefer-200/Yeo-7.
- Original ReHo/fALFF, SSAE, XAI, ROAR, atlas redefinition and atlas comparison are proposed for removal, not marked complete.
- This is a material scope/novelty change and requires supervisor approval.
- Full readiness review: docs/PROPOSAL_READINESS_REVIEW.md.

## CI
- Latest CI: [50159714586](https://github.com/MehdiGhouryani/ASD-fMRI-XAI/actions/runs/50159714586), success, commit 2c52510b04ce815d5a65a516f2e08da489897a0b.
- Compile: passed. Unit tests: 10 passed.
- CI validates code and synthetic tests, not scientific outcomes.
