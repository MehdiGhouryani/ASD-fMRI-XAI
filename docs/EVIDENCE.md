# Evidence registry

This file is the source of truth for evidence status. Do not upgrade report-only or metadata-only claims to verified results.

## AUDIT-001 — NYU results ZIP (verified archive inspection)

- Source: supplied ABIDE_NYU_results.zip.
- SHA-256: 8bfee8b771285d2ef160fd2cfa0d7328082693cec92c7e24f2f42557c0d1a025
- Audit: reports/audits/preliminary_archive_audit.md and .json.
- Result: 6 processed fMRI cases (6 ASD, 0 controls); six time series (176×400); six raw Pearson FC matrices (400×400); ASD mean FC only.
- overall_report.txt explicitly says classification skipped.
- No ReHo/fALFF, SSAE, XAI, ROAR, group comparison or new atlas outputs.
- Scope: integrity/descriptive audit only, not a clinical or between-group result.

## AUDIT-002 — phenotype metadata (verified metadata counts)

- Source: supplied Pheno.csv and duplicate Phenotypic_V1_0b_preprocessed1.csv.
- Audit utility: scripts/audit_phenotype.py; tests: tests/test_phenotype_audit.py.
- Report: reports/audits/phenotype_cohort_audit.md and .json.
- Full metadata: 1,112 (539 ASD, 573 controls).
- Age 7–64 + FILE_ID + FD <=0.2 gives 883 (408/475); omitting the age floor gives 884 (408/476).
- Age <=12 + FILE_ID + FD <=0.2 gives 234 (110/124); rater-QC variants give 217, 233 or 216.
- The report's N=193 and its group split cannot be reproduced from supplied files.
- FILE_ID and phenotype QC do not prove that the corresponding BOLD scan was downloaded, processed or retained.

## REPORT-001 — WSL multisite analysis (report-only)

- Source: practical report, pages 5–7 and 21–29.
- Describes N=193 children with AGE_AT_SCAN <=12, Schaefer-200/Yeo-7, parcel homogeneity, FC/Fisher-Z, 28 network measures, OLS, FDR, 5,000 within-site permutations and QC-FC.
- Exact cohort manifest, ASD/control split, source code and A–F output tables are absent.
- All methods and numeric claims remain report-only.

## CODE-001 — supplied t1.py (static review)

- Review: docs/IMPLEMENTATION_REVIEW.md.
- Contains syntax/runtime blockers; provenance relative to the ZIP is unverified.
- NYU Schaefer-400 FC pipeline; raw Pearson; Logistic Regression coded but skipped.
- No ReHo/fALFF/SSAE/XAI/ROAR/new-atlas implementation is evidenced.

## SCOPE-001 — reduced proposal candidate

- Candidate: multisite Schaefer-200/Yeo-7 cortical FC + parcel homogeneity.
- Original ReHo/fALFF, SSAE, XAI, ROAR, new parcellation and atlas-comparison commitments are proposed for removal, not marked complete.
- Material change to approved scope and novelty; supervisor approval required.
- Exact changes: docs/PROPOSAL_CHANGE_MATRIX.md.

## CI

- Latest CI: [50164017278](https://github.com/MehdiGhouryani/ASD-fMRI-XAI/actions/runs/50164017278), success on the current main commit 7cfff5106c7730a40bb86000920fe88262587bf5.
- Compile: passed. Unit tests: 10 passed.
- CI checks Python compilation and synthetic tests only; it does not validate neuroimaging science.
