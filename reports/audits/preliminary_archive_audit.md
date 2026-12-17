# Preliminary audit — ABIDE_NYU_results.zip

**Status:** archive inspection only; not a validated study result.

## Archive
- Run date recorded: 2026-10-29 12:58:21
- Files: 86; uncompressed: 57,068,765 bytes
- SHA-256: 8bfee8b771285d2ef160fd2cfa0d7328082693cec92c7e24f2f42557c0d1a025

## Cohort and file availability
- NYU phenotype rows: 135 (61 ASD; 74 controls)
- fMRI availability: 6 ASD, 0 controls
- T1 availability: 33 ASD, 30 controls
- Both T1 and fMRI: 5 ASD, 0 controls
- Inventory: 125 paths; 119 MISSING, 6 FOUND_BY_FILENAME
- T1 inventory: 193 discovered, 63 matched/QC rows, 30 preview images

## Actual products
- 6 ROI time-series arrays, each 176×400
- 6 FC matrices, each 400×400
- One ASD mean FC matrix; no control mean or group-difference matrix
- Mean absolute off-diagonal FC per subject: min 0.1636, median 0.2023, max 0.5234
- NIfTI files in ZIP: 1 (the atlas); Python sources: 0; notebooks: 0
- processing_errors.csv contains no error rows

## Missing evidence
No control FC, group-difference matrix, edgewise group statistics, top-30 edges, temporal-variability group statistics, classifier metrics or out-of-fold predictions. No ReHo, fALFF, SSAE, XAI, ROAR or newly defined atlas outputs.

## Findings
- All six processed fMRI cases are ASD; none is a control. This archive cannot support a two-group comparison or classifier validation.
- overall_report.txt explicitly states classification was skipped because at least three processed cases per group were required. Logistic Regression is coded in the supplied script but was not executed in this run.
- The practical report's later descriptions of NYU edgewise group statistics and classifier metrics conflict with the actual ZIP inventory and the six-versus-zero group count.
- All six time series are finite with no NaN. All six saved Pearson matrices were reproduced exactly from the saved time series; the ASD mean matrix equals their arithmetic mean.
- There are 79,800 unique off-diagonal edges per 400-ROI matrix. Mean absolute r across all six subjects and these edges is 0.24718, descriptive only.
- The masker uses zscore_sample. Sample temporal SD of the standardized ROI series is approximately one by construction; it is not an independent physiological result.
- The NYU extraction step does not specify TR, temporal filter, confound regressors or sample mask. Derivative provenance remains unverified.
- T1 QC is structural QC, not BOLD QC. The NYU script sets RUN_FREESURFER=False.
- This is a separate NYU Schaefer-400 pilot, not the report's WSL multi-site Schaefer-200 cohort of 193 children.

## Repository handling
The ZIP includes participant-level phenotype/clinical fields, subject-linked time series/connectivity, anatomical preview images and cache files. Do not commit the ZIP or those files to the public repository. Keep source data and participant-level outputs in approved storage; publish only reviewed, non-identifying aggregates.

## Conclusion
The ZIP verifies a small technical FC pilot in six ASD cases only. It does not verify group differences, classification or the 193-child multi-site analysis.
