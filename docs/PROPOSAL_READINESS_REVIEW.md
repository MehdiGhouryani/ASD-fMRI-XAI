# Proposal readiness review — evidence-first revision

**Updated:** 2026-12-18  
**State:** Evidence audit complete; exact proposal change matrix prepared; final proposal not rewritten.  
**Constraint:** The user has no additional source data or outputs available. Do not request further files, assume hidden data, download substitute data or invent results.

## Executive finding

The approved 19-page proposal and the 35-page practical report describe materially different research scopes.

The approved proposal centers on:
- Voxelwise BOLD analysis, ReHo/KCC and fALFF.
- SSAE + Softmax classification.
- SHAP, Integrated Gradients, GradientSHAP, DeepLIFT and LIME.
- ROAR evaluation.
- XAI-guided voxel clustering and new functional boundaries.
- AAL/Brodmann comparison and ADOS associations.

The practical report describes two separate runs:

1. **WSL multisite pediatric run:** 193 children with AGE_AT_SCAN <=12, Schaefer-200/Yeo-7, ROI time series, parcel homogeneity, FC/Fisher-Z, 28 network measures, OLS, FDR, within-site permutation and QC-FC. The report names output tables, but the exact cohort manifest, group split, source code and A–F tables were not supplied. Treat these methods and outcomes as report-only claims.
2. **NYU Colab run:** Schaefer-400, six processed fMRI cases (6 ASD, 0 controls), six ROI time series and six Pearson FC matrices. The archive verifies the arrays and matrices but cannot support group comparisons or classification.

The recommended revision is a narrower Schaefer-200/Yeo-7 FC + parcel-homogeneity proposal, conditional on supervisor approval. It is not a claim that the original XAI/SSAE/ROAR/new-atlas objectives were completed.

## Files and evidence reviewed

- Approved proposal PDF, 19 pages.
- Practical report PDF, 35 pages.
- Pheno.csv and duplicate Phenotypic_V1_0b_preprocessed1.csv.
- phenotypic_youth.csv, phenotypic_NYU.csv and fmri_files_NYU.csv.
- Supplied t1.py.
- ABIDE_NYU_results.zip, 86 files and 57,068,765 uncompressed bytes.
- Metadata for the separate Drive file abide_t1.zip; its contents were not inspected and it is not evidence of usable BOLD data.

## Cohort reconciliation

| Source/filter | N | ASD | Control | Interpretation |
|---|---:|---:|---:|---|
| Full Pheno.csv | 1,112 | 539 | 573 | Phenotype metadata |
| Age 7–64 | 1,111 | 539 | 572 | Metadata filter |
| Age 7–64 + FILE_ID + FD <=0.2 | 883 | 408 | 475 | Metadata eligibility only |
| FILE_ID + FD <=0.2, no age floor | 884 | 408 | 476 | Includes a 6.47-year-old control |
| Age <=12 + FILE_ID + FD <=0.2 | 234 | 110 | 124 | Metadata candidate only |
| Child candidate + rater 2 OK | 217 | 102 | 115 | Metadata candidate only |
| Child candidate + rater 3 OK | 233 | 110 | 123 | Metadata candidate only |
| Child candidate + both raters OK | 216 | 102 | 114 | Metadata candidate only |
| WSL multisite run | 193 | Unknown | Unknown | Report-reported, not independently verified |
| NYU phenotype subset | 135 | 61 | 74 | Phenotype records |
| NYU processed BOLD | 6 | 6 | 0 | Verified archive |

The 884 count is not compatible with a strict minimum age of seven: it includes one control aged 6.47. Applying age 7–64 gives 883. Neither number is a processed-scan count.

The report's 193-child selection includes PCP quality_checked=True, but that flag is not an explicit field in the supplied phenotype CSV. Available age/FILE_ID/FD and rater filters do not reproduce 193. The exact ASD/control split is unavailable. The metadata has 20 distinct SITE_ID labels while the report refers to 17 centers; site coding should not be silently equated.

## WSL multisite run — report-only

The report describes:
- CPAC/PCP preprocessed BOLD in MNI152.
- 0.01–0.1 Hz band-pass; GSR disabled in the main analysis.
- Schaefer-200 with seven Yeo networks.
- ROI time series and parcel homogeneity computed as mean pairwise voxel-series Pearson correlation within each parcel.
- Pearson FC, Fisher r-to-z and 28 within/between-network summaries.
- OLS with group, age, sex, mean FD and site indicators.
- FDR across four described test families.
- 5,000 within-site permutations with max-|t| correction for 28 network-level metrics.
- QC-FC over 19,900 edges and GSR/FD <=0.15 sensitivity analyses.

The report names demographics.csv, site_table.csv, A_network_fc.csv, B_parcel_homogeneity.csv, C_global_measures.csv, D_edge_fc.csv, E_network_permutation.csv and F_qcfc.csv. None of those tables or the exact 193-person manifest is in the supplied files. The reported ~69% QC-FC result is not independently verifiable.

The report's Schaefer-200 analysis is ROI/parcel/network level. Parcel homogeneity is not voxelwise ReHo/KCC. The reported band-pass derivative does not establish a valid full-spectrum fALFF denominator.

## NYU run — verified archive audit

The ZIP verifies:
- 135 phenotype records (61 ASD, 74 controls).
- 6 processed fMRI cases (6 ASD, 0 controls).
- 6 time-series arrays, each 176×400.
- 6 raw Pearson FC matrices, each 400×400.
- One ASD mean FC matrix only.
- No control mean FC, group-difference matrix, group statistics, classifier metrics, ReHo/fALFF, XAI, ROAR or learned atlas.

The ZIP's overall_report.txt explicitly says classification was skipped because at least three processed cases per group were required. The report's later descriptions of NYU edgewise group statistics, temporal-variability group statistics and classifier metrics conflict with the actual archive inventory. Those claims must not be treated as completed results.

The six matrices were reproduced exactly from the saved time series. Mean absolute off-diagonal r of 0.24718 is descriptive/integrity information only, not a group effect or clinical finding. The script's sample SD of z-scored ROI series is approximately one by construction and is not an independent physiological measure.

## Static review of supplied t1.py

The supplied source is not runnable as provided:
- Empty except block in write_excel_optional.
- Unterminated atlas warning f-string.
- Undefined report_text.
- RESULTS directory not explicitly initialized.
- The ZIP may have been produced by a different notebook/script version; provenance is unverified.

The script describes a single-site NYU Schaefer-400 workflow. It uses raw Pearson FC, does not specify TR/filter/confounds/sample mask in the extraction call, and includes Logistic Regression code that was skipped. T1 QC is structural, not functional BOLD QC.

## Decision options

### Option A — recommended, subject to supervisor approval
Narrow the proposal to the report-described multisite Schaefer-200/Yeo-7 workflow: ROI time series, parcel homogeneity, FC/Fisher-Z, network summaries, covariate-adjusted group statistics and documented motion/site QC. Remove unexecuted voxelwise, deep-learning, XAI, ROAR and new-atlas claims. Clearly disclose that N=193 and the group split are report-only and that the numeric WSL results cannot be independently verified.

### Option B — retain the original approved scope
Keep ReHo/fALFF, SSAE + Softmax, XAI, ROAR, new parcellation and atlas comparisons. This is not supported by the supplied outputs. It would require new data access and execution; it cannot be represented as completed from the current evidence.

### Option C — use only NYU ZIP
This yields a six-case ASD-only technical FC pilot. It cannot support an ASD/control comparison, classifier validation or diagnostic claim. It is not a defensible substitute for the original comparative thesis.

## Final recommendation

Use Option A only after the supervisor approves the material reduction in scope and novelty. If the supervisor requires verified sample counts or actual inferential tables, the current evidence package is insufficient; no wording change can supply the missing cohort manifest or output tables.

The exact section-by-section plan is in docs/PROPOSAL_CHANGE_MATRIX.md. No proposal text has yet been rewritten.
