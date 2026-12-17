# Review of the supplied t1.py and current implementation

**Review status:** static source review; the supplied file is not runnable as provided.

## 1. Execution blockers
- write_excel_optional() has an empty except block (syntax error).
- The atlas-label warning contains an unterminated f-string (syntax error).
- report_text is referenced at the end but is never defined.
- RESULTS is not explicitly created before the first writes.
- The ZIP may have been produced by a different notebook/script version; do not assume the uploaded source generated it.

## 2. Actual scope
The script is configured for phenotypic_NYU.csv and a single-site NYU run. It performs T1 structural QC, optional FreeSurfer (disabled), Schaefer-400 ROI time-series extraction and raw Pearson FC. It does not implement voxelwise ReHo/fALFF, SSAE, XAI, ROAR, XAI-guided parcellation, atlas comparison or ADOS association.

## 3. NYU run outcome
The ZIP overall_report.txt confirms 135 phenotype records (61 ASD, 74 controls), 6 processed fMRI cases (6 ASD, 0 controls), and classification skipped. The code gates classification on at least 3 processed cases per group. Group edgewise tests similarly require at least 2 cases per group. Neither can produce a valid two-group result from this run.

## 4. Methodological issues
- The masker uses detrending and zscore_sample; no explicit TR, temporal filter, motion/confound regressors or sample mask are supplied in the script.
- FC is raw Pearson r; no Fisher-Z transform is applied in this script.
- Non-finite correlations are silently replaced with zero, potentially hiding invalid ROI series.
- The script computes temporal SD from z-scored ROI series. Sample SD is approximately one by construction and is not an independent physiological variability measure.
- The classifier's imputation, scaling and feature selection are inside a scikit-learn Pipeline, which is positive fold hygiene. However, the CV is not nested or site-aware and no classifier metrics were produced.
- T1 QC is not functional BOLD QC.

## 5. Relation to the practical report
The report describes a separate WSL multi-site Schaefer-200 analysis (reported N=193) and a Colab NYU Schaefer-400 pilot. The corresponding WSL manifest and A–F tables are not in the supplied ZIP. The report's later claims about NYU edgewise group statistics and classifier metrics conflict with the actual ZIP and overall_report.txt.

The WSL report describes CPAC/PCP, MNI152, band-pass 0.01–0.1 Hz, GSR disabled, ROI/parcel homogeneity, FC, OLS, FDR, within-site permutation and QC-FC. These are report-only until their source tables/code are independently available.

## 6. Recommendation
Do not incrementally patch this NYU script into the primary multi-site analysis. For the proposal revision, retain only the methods supported by the report and clearly mark the multi-site cohort/results as report-only. No new imaging pipeline is authorized in this phase.
