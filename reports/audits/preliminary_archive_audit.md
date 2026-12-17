# Preliminary audit — ABIDE_NYU_results.zip

**Status:** archive inspection only; not a validated study result.

## Archive
- Run date recorded: 2026-10-29 12:58:21
- Files: 86; uncompressed: 57,068,765 bytes
- SHA-256: 8bfee8b771285d2ef160fd2cfa0d7328082693cec92c7e24f2f42557c0d1a025

## Cohort and file availability
- NYU phenotype rows: 135 (61 ASD; 74 controls)
- Age summary: min 6.47, median 11.69, max 17.88
- Phenotype mean-FD summary (mm): min 0.0161, median 0.0607, max 0.3722
- Processed subset age summary: min 7.13, median 10.03, max 13.20
- Processed subset mean-FD summary (mm): min 0.0301, median 0.0472, max 0.1909
- fMRI availability: 6 ASD, 0 controls
- T1 availability: 33 ASD, 30 controls
- Both T1 and fMRI: 5 ASD, 0 controls
- Inventory: 125 paths; 119 MISSING, 6 FOUND_BY_FILENAME
- T1: 193 discovered (as reported), 63 matched/QC rows, 30 preview images

## Actual products
- ROI time-series arrays: 6; FC matrices: 6
- Timepoints: 176; ROIs: 400
- Mean absolute off-diagonal FC: min 0.1636, median 0.2023, max 0.5234
- ASD mean FC matrix present: yes
- NIfTI files in ZIP: 1 (the atlas); Python sources: 0; notebooks: 0
- Cache metadata files: 6
- Extraction settings: no supplied confounds or sample mask; TR, high-pass and low-pass unspecified; detrend true; zscore_sample; no smoothing.
- processing_errors.csv contains no error rows.

## Missing evidence
- Missing expected files: FC_mean_Control.csv, FC_difference_ASD_minus_Control.csv, edgewise_FC_group_statistics_FDR.csv, top_30_edges_by_FDR.csv, ROI_temporal_variability_group_statistics.csv, classification_CV_metrics.json.
- ReHo files: 0; fALFF files: 0; XAI files: 0; ROAR files: 0.

## Findings
- The archive contains only a small, single-group NYU fMRI result; it cannot support ASD-vs-control inference or classifier validation.
- ROI-level Schaefer FC does not replace voxel-wise ReHo/fALFF.
- T1 QC is structural QC, not functional BOLD QC.
- All six processed scans are ASD; none is a control. The six time series are 176 × 400 and the FC matrices are 400 × 400.
- Cached extraction used no supplied confounds/sample mask; TR and temporal filters were unspecified at this extraction step. Verify whether nuisance regression/filtering were already done in the input derivative.
- The six processed scans have mean FD <= 0.2 mm, but this is not complete functional QC. One case has mean absolute off-diagonal FC 0.5234 versus 0.1636–0.2073 for the other five; review it, do not automatically exclude.
- Saved FC is raw Pearson r; Fisher-Z transformation is not evidenced.
- The archive contains no runnable source code or environment manifest and is dated 2026-10-29.
- The 135-person NYU cohort spans ages 6.47–17.88; the six available scans span 7.13–13.20. This is not the full planned ABIDE-I cohort or a strict under-12 cohort.
- The six scans were found by filename rather than their inventory paths. Verify exact derivative provenance.

## Numerical integrity checks
- All six ROI time-series arrays are 176 × 400, finite, and contain no NaN values. zscore_sample was applied; their common temporal standard deviation (~0.9972) is a standardization consequence, not evidence of identical physiology.
- All six individual FC matrices are 400 × 400, finite, symmetric, with unit diagonal.
- The ASD mean FC matrix is 400 × 400; CSV and NPY copies agree to numerical precision and equal the arithmetic mean of the six individual matrices.
- These are integrity checks, not statistical or clinical validation.

## Repository handling
The ZIP includes participant-level phenotype/clinical fields, subject-linked time series/connectivity, anatomical preview images and cache files. Do not commit the ZIP or those files to the public repository. Keep source data and participant-level outputs in approved Drive storage; publish only reviewed, non-identifying aggregates and reproducibility metadata.

## Next gate
Obtain the Drive dataset link and current execution script. Reproduce the cohort flow, verify file provenance and confirm an unfiltered derivative for fALFF before running the main analysis.
