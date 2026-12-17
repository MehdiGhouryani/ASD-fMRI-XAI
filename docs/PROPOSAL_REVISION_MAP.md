# Proposal revision map

This map translates the supervisor/reviewer requests into a revised proposal structure. It is a working draft; retain the approved proposal as the baseline and obtain approval for substantive changes.

## 1. Title and abstract
- Preserve the approved title unless the supervisor explicitly authorizes a change.
- State the target population, ABIDE-I resting-state fMRI, voxel-wise BOLD measures, SSAE + Softmax, XAI/ROAR and XAI-guided functional parcellation consistently.
- Do not claim that a method or result has already been completed when it is only planned.

## 2. Problem statement and novelty
- Explain why voxel-wise local activity (ReHo/fALFF), regional connectivity and explainable deep learning are complementary but distinct.
- Frame the main novelty as evidence-based functional-region refinement from reliable model explanations and BOLD functional similarity.
- Avoid adding structural FreeSurfer analysis or Intrinsic Ignition as core objectives unless separately approved.

## 3. Objectives and research questions
1. Compare ASD and control groups using voxel-wise ReHo and fALFF.
2. Characterize regional functional connectivity and parcel homogeneity separately from voxel-wise measures.
3. Develop and evaluate SSAE + Softmax for ASD/control classification.
4. Compare SHAP, Integrated Gradients, GradientSHAP and DeepLIFT; resolve whether LIME is also mandatory.
5. Validate explanation faithfulness using ROAR against random feature removal.
6. Generate XAI-guided functional regions and compare them with Schaefer, AAL and Brodmann.
7. Test stability/reproducibility and examine ADOS associations when valid data exist.

## 4. Population and sampling
- The approved proposal plans 884 participants (408 ASD, 476 controls), from an initial ABIDE-I pool of 1,112 and age range 7–64.
- Treat these as planned figures, not observed counts. Recompute the final cohort from available scans and predeclared QC.
- Do not substitute the NYU 135-person subset or a child-only subset without explicitly revising and approving the population definition.
- Report a flow diagram with counts after each criterion, by group and site.

## 5. Data and preprocessing
- Identify each ABIDE-I/PCP derivative and preprocessing pipeline precisely.
- Verify 4D BOLD, TR, scan length, spatial geometry, mask, motion and nuisance-regression provenance.
- Use an appropriate non-band-pass derivative for fALFF; do not compute total spectral power from a band-pass-filtered input.
- Document whether filtering, global signal regression and nuisance regression were already performed. Avoid duplicate preprocessing.

## 6. Voxel-wise functional maps
- ReHo: Kendall's coefficient of concordance using the center voxel and its 26 neighbors; specify edge-mask handling and invalid time-series policy.
- fALFF: define the low-frequency band, total-spectrum denominator, power/amplitude convention, sampling frequency and treatment of DC/Nyquist bins.
- Generate individual NIfTI maps, then group-level effect/statistical maps with covariate control and multiple-comparison correction.

## 7. Regional connectivity
- Keep atlas-based ROI time series, FC matrices and parcel homogeneity as a separate analysis stream.
- Apply Fisher-Z where specified before group-level inference and document diagonal handling.
- Produce group summaries and corrected edge-wise statistics only when both groups and adequate sample sizes are available.

## 8. SSAE + Softmax
- Primary model: stacked sparse autoencoder with unsupervised pretraining, then supervised fine-tuning with Softmax.
- Logistic regression may remain a baseline, not replace the primary model.
- Implement five-fold evaluation with the stated 64% training, 16% validation and 20% test allocation per outer fold.
- Keep all scaling, feature selection, imputation, confound handling, pretraining and tuning inside training partitions. Preserve subject-disjoint splits and report uncertainty and class-wise metrics.

## 9. XAI and ROAR
- Implement SHAP, Integrated Gradients, GradientSHAP and DeepLIFT; decide explicitly whether LIME is retained.
- Record baselines/backgrounds, target class, fold, feature-to-voxel mapping and random seeds.
- ROAR: rank features, remove matched fractions, retrain the model from scratch for each fraction and compare with random removal under identical splits.

## 10. XAI-guided functional parcellation
- Combine validated XAI importance with BOLD functional similarity/connectivity and spatial constraints.
- Produce actual NIfTI label maps with reproducible cluster/boundary definitions.
- Compare on common spatial support with Schaefer, AAL and Brodmann using overlap, homogeneity, network coherence, silhouette and stability measures.
- Evaluate split-half and cross-pipeline reproducibility; do not use held-out test data to learn regions.

## 11. Clinical and statistical analysis
- ADOS association is conditional on valid, comparable scores and sufficient ASD participants. Document module, missingness and scoring.
- Control age, sex, site, motion and FIQ where available and justified.
- Predefine tests, effect sizes, confidence intervals and FDR/multiplicity correction.
- Separate group-level inference from predictive evaluation.

## 12. Expected outputs and feasibility
- List individual/group ReHo and fALFF maps, FC results, SSAE metrics, XAI maps, ROAR curves, new atlas maps, atlas comparisons and ADOS analysis if available.
- Include runtime/storage requirements, data availability, compute limits and a realistic schedule.
- The final Chapter 3 must describe the method actually approved and executed; Chapter 4 must contain measured results, not proposed values.

## Approval gates
- Cohort change, age restriction, preprocessing choice, model input representation, XAI method list and atlas-learning strategy must be resolved before full execution.
- Any unavailable data or infeasible analysis must be documented and discussed with the supervisor, not silently replaced.
