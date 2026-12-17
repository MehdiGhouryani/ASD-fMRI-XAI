# Implementation review — supplied t1.py and current outputs

## Supplied t1.py
The file does not parse as valid Python:
1. \`write_excel_optional()\` has an empty \`except\` block at line 114.
2. After adding a minimal exception body, parsing reaches an unterminated warning f-string at line 371.
3. \`report\` is referenced in the empty-fMRI branch but is never defined.
4. \`report_text\` is written at the end but is never defined.
5. The results directory is not explicitly created before early writes; execution depends on pre-existing directory state.

The script is a single-site NYU workflow using Schaefer-400 ROI time series and raw Pearson FC. Its classifier is Logistic Regression, not SSAE+Softmax. The ZIP confirms that classification was skipped.

## NYU ZIP
- 6 processed BOLD files: 6 ASD, 0 controls.
- 6 time series, each 176x400; 6 Pearson FC matrices, each 400x400.
- No control FC, group-difference matrix, edgewise group tests, classifier metrics, ReHo/fALFF, XAI, ROAR or new atlas.
- The archive's extraction cache shows no TR, high/low-pass filter, confounds or sample mask supplied to the ROI extraction call.
- T1 QC is structural QC, not functional BOLD QC.
- All six processed cases have reliable ADOS Module 3 metadata; n=6 is not sufficient for a robust clinical association.

## WSL multisite report
The report describes a different pipeline: CPAC/PCP, Schaefer-200/Yeo-7, parcel homogeneity, FC/Fisher-Z, OLS/FDR, within-site permutations and QC-FC. The exact manifest, group split, code and named A–F CSV tables are not present. Treat these claims as report-only.

## Scientific implementation missing
The repository currently has no runnable modules for:
- voxelwise ReHo/KCC and fALFF;
- SSAE+Softmax and fold-safe evaluation;
- SHAP, Integrated Gradients, GradientSHAP and DeepLIFT;
- ROAR with retraining/random baseline;
- XAI-guided spatial clustering/new NIfTI atlas;
- Schaefer/AAL/Brodmann comparisons;
- new-region homogeneity/stability/reproducibility;
- ADOS association.

## Consequence
Do not patch the NYU Logistic Regression pilot and label it as the professor's required method. First define the cohort/input representation and the separate voxelwise/ROI pipelines. Current files do not support claiming the missing analyses as completed.
