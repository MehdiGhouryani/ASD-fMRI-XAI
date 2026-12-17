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

## Recheck of saved outputs (2026-12-17)
- Archive SHA-256 matches the original audit. Read overall_report.txt and processed_subjects.csv directly; classifier status is explicitly skipped because at least three processed subjects per group were required by that run. No Logistic Regression performance exists for this run.
- Recomputed Pearson matrices from the six saved ROI arrays (NumPy corrcoef, rowvar=False); maximum absolute difference from the saved matrices: 0.0. Their arithmetic mean also exactly matches FC_mean_ASD.npy.
- 79,800 unique off-diagonal edges per subject (400 × 399 / 2). Mean absolute r over all six subjects and these edges: 0.2471800578521679. Mean signed r: 0.18675620812898036. Mean absolute r of the group-average matrix: 0.19001087332339622 (different statistic). Fraction of negative subject-edge r values: 0.24818086883876359.
- Sample temporal SD after standardization is 1 to numerical precision (ddof=1); population SD is approximately 0.997155 (ddof=0). Neither is evidence of physiological temporal variability; do not retain this measure as an independent finding.
- One processed case has substantially higher mean absolute FC (0.5234), and the underlying functional scans and preprocessing remain unavailable for QC. No subject was excluded or new scientific hypothesis tested in this recheck.
- These are descriptive summaries and arithmetic consistency checks on existing arrays, not between-group results, biological validation, or a new imaging experiment.

## Repository handling
The ZIP includes participant-level phenotype/clinical fields, subject-linked time series/connectivity, anatomical preview images and cache files. Do not commit the ZIP or those files to the public repository. Keep source data and participant-level outputs in approved Drive storage; publish only reviewed, non-identifying aggregates and reproducibility metadata.

## Next gate
Under the revised evidence-first scope, prioritize recovery of the original WSL Schaefer-200 cohort manifest and result tables (data/README.md). If these cannot be recovered, seek approval for a descriptive pilot or a minimal comparative rerun. No automatic fALFF or other new method implementation.
