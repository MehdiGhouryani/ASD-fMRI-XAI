# Review of the supplied t1.py and current implementation

**Review status:** static source review; the script was not executed because it is syntactically invalid.

## 1. Immediate execution blockers

The supplied file cannot be parsed as Python:
- write_excel_optional() ends with an except Exception as exc: that has no body.
- The atlas-label warning contains an unterminated f-string.
- report is referenced in the no-fMRI and empty-result branches without being defined.
- report_text is written at the end but is never defined.
- RESULTS is not created before the first possible CSV writes.

A temporary in-memory repair of the two syntax defects allows parsing, but does not resolve the undefined report variables or the scientific design issues. The supplied file must not be treated as a reproducible runnable pipeline.

## 2. Scope mismatch

The script is configured for phenotypic_NYU.csv and filters to NYU when a site column exists. It therefore implements a single-site subset, not the approved full multi-site ABIDE-I cohort. It also discovers one first-matching T1/fMRI file per subject from filenames, without a deterministic derivative-selection policy across CPAC, DPARSF and CCS.

The script performs:
- T1 structural image summaries and preview plots;
- optional FreeSurfer reconstruction (disabled by default);
- Schaefer-400 ROI time-series extraction;
- Pearson ROI connectivity matrices and exploratory group comparisons;
- an exploratory Logistic Regression classifier.

It does not implement voxel-wise ReHo or fALFF, SSAE + Softmax, the requested XAI methods, ROAR, XAI-guided functional parcellation, atlas comparisons, or ADOS association analysis.

## 3. Methodological gaps

- NiftiLabelsMasker uses detrending and sample z-scoring, but no explicit TR, temporal filter, motion/confound regressors or sample mask are supplied in the script.
- The FC output is raw Pearson correlation. The proposal specifies Fisher-Z for group-level inference; no Fisher-Z transform is applied.
- Non-finite correlations are silently replaced with zero and the diagonal is set to one. This can hide invalid/constant ROI time series; invalid features should be flagged and handled transparently.
- Edge-wise tests are unadjusted for age, sex, site, motion and FIQ; Welch t-tests plus FDR alone do not control these confounders.
- The classifier is Logistic Regression, not SSAE + Softmax. Its imputation, scaling and feature selection are inside a scikit-learn Pipeline, which is good fold hygiene, but the code does not implement the proposal's 64/16/20 train/validation/test allocation, nested model selection, site-aware evaluation or explicit confound handling.
- CV folds are reduced to the minimum group count, rather than always implementing the specified five-fold design. Small-sample performance would be unstable.
- No ReHo/fALFF input-provenance checks exist. In particular, fALFF needs a suitable non-band-pass time series and verified TR.
- T1 QC is not functional BOLD QC. A visually acceptable T1 image does not establish low motion or valid BOLD preprocessing.

## 4. Report alignment

The current report describes two different populations: a multi-site child cohort of 193 and a NYU-only subset of 135. It also devotes substantial space to T1 QC and FreeSurfer. Those structural analyses are not core methods in the approved proposal and should be removed from the main methodology/results unless the supervisor explicitly approves them as a separate objective.

The NYU result ZIP is not evidence for the 193-person child cohort or the 884-person full cohort. It contains only six processed fMRI participants, all ASD, with no processed controls.

## 5. Rebuild recommendation

Do not patch this script incrementally into the final pipeline. Rebuild a modular, config-driven pipeline with:
1. immutable cohort manifest and explicit inclusion/exclusion flow;
2. derivative provenance, NIfTI geometry/TR checks and BOLD-specific QC;
3. separate voxel-wise ReHo/fALFF and ROI connectivity branches;
4. group inference with predeclared covariates and multiple-comparison control;
5. subject-disjoint nested evaluation for SSAE + Softmax;
6. fold-specific XAI, ROAR retraining and leakage-safe functional parcellation;
7. ADOS module-aware analysis where valid;
8. aggregate-only public outputs and subject-level outputs kept in Drive.

The ZIP and the supplied script may come from different execution states. Do not assume the script reviewed here generated the previously supplied ZIP.
