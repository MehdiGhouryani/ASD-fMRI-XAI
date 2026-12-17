# Proposal correction matrix — professor's 12 requirements only

**Scope:** preserve the approved research objectives. No proposal-wide scope reduction is accepted. No final prose rewrite has been made.

## Fixed rule
The current title remains. ReHo, fALFF, SSAE+Softmax, the four professor-required XAI methods, ROAR, XAI-guided region redefinition, atlas comparisons, stability/reproducibility and conditional ADOS analysis all remain in the project.

## Section-by-section correction

| Proposal section | What will be corrected |
|---|---|
| Title and keywords | Keep title; standardize/add technical keywords for ReHo/KCC, fALFF, SSAE+Softmax, SHAP, Integrated Gradients, GradientSHAP, DeepLIFT, ROAR, atlas comparison and ADOS. |
| Problem statement | Explicitly distinguish voxelwise activity maps from ROI connectivity and explain why XAI is used to redefine regions. |
| Significance | Keep original scientific motivation; make each claimed benefit traceable to an actual planned metric/output. |
| Literature review | Add/verify methodological sources for ReHo/KCC, fALFF, SSAE, the four XAI methods, ROAR, clustering, atlas comparisons and stability. |
| Novelty | Preserve XAI-guided new-region definition and ROAR validation; describe as planned contribution, not an achieved result. |
| General/specific objectives | Explicitly list all 12 requirements and the deliverables they produce. |
| Research questions | Include group differences in ReHo/fALFF, SSAE classification, XAI reliability, ROAR validity, new-region quality, atlas agreement and conditional ADOS association. |
| Hypotheses | Make each hypothesis measurable; do not predeclare a winning XAI method, a specific significant region or a guaranteed accuracy. |
| Operational definitions | Correct and separate ReHo, fALFF, ROI-FC, parcel homogeneity, SSAE, attribution scores, ROAR, new parcellation, atlas overlap, stability and ADOS. |
| Methodology | Split into cohort/QC; voxelwise ReHo/fALFF; ROI connectivity; SSAE+Softmax; XAI; ROAR; XAI-guided clustering; atlas comparison; stability/reproducibility; ADOS if valid. |
| Variables | Separate group label, voxelwise outcomes, ROI/edge features, model predictions, attribution maps, atlas metrics, covariates and clinical scores. |
| Population/sample | Reconcile proposal N=884 with report N=193 and the actual file availability; report final ASD/control counts only from a subject-level processed manifest. |
| Data collection/software | Specify BOLD derivatives, TR, confounds, masks and libraries needed for voxelwise maps, SSAE, XAI and NIfTI atlas creation. |
| Execution/statistics | Define KCC/26-neighbour ReHo, full-spectrum fALFF, group GLM/permutation/FDR, five-fold evaluation, ROAR, atlas metrics and ADOS correlation. |
| References | Add/verify primary sources for every required method. |
| Timeline | Allocate explicit milestones for each missing analysis and final output package. |
| Administrative repeated title | Keep the approved title consistent; no new title is proposed. |

## Method-level corrections

### 1. Cohort
- Report the full filter flow: initial phenotype N, age restriction, FILE_ID, FD, PCP QC, available BOLD files, readable scans, final ASD and Control.
- The proposal's 884/408/476 includes one control aged 6.47; strict age 7–64 gives 883/408/475.
- The practical report's 193-child cohort is report-only; the supplied phenotype file lacks the PCP \`quality_checked\` field and the group split/manifest is absent.
- Keep ASD and Control manifests separate. The NYU ZIP currently has 6 processed ASD and 0 Control; do not use it for group comparison.

### 2. Voxelwise indices
- ReHo: KCC over the centre voxel and its 26 neighbours (27 time series in the local neighbourhood); create one NIfTI map per subject.
- fALFF: define the low-frequency band and calculate low-frequency amplitude divided by full-spectrum amplitude; use data before band-pass filtering for the denominator.
- Run separate voxelwise ASD-vs-Control statistics and multiple-comparison correction.
- Do not substitute ROI parcel homogeneity for ReHo.

### 3. ROI connectivity
- Keep atlas-based ROI time series and FC in a separate branch.
- Define Pearson/partial correlation and Fisher-Z consistently.
- State clearly that ROI connectivity is not voxelwise ReHo/fALFF.

### 4. SSAE + Softmax
- Make SSAE+Softmax the specified primary model, not one option among CNN/GNN alternatives.
- Define model input (voxelwise maps, ROI edges or a justified multimodal vector), latent layers, sparsity, pretraining, fine-tuning and Softmax output.
- Use five-fold CV with all fitted preprocessing/feature selection inside training folds; test folds remain untouched.

### 5. XAI and ROAR
- Explicitly apply SHAP, Integrated Gradients, GradientSHAP and DeepLIFT to the same trained SSAE+Softmax model.
- Define background/reference data and how feature attributions become voxel maps.
- ROAR: remove top-ranked features at multiple fractions, retrain from scratch after each removal and compare with repeated random-feature removal.

### 6. New regions and atlas comparison
- Aggregate XAI maps across valid folds, threshold and spatially cluster voxel importance into contiguous regions.
- Export a labelled NIfTI atlas.
- Compare with Schaefer, AAL and Brodmann in a common space using defined overlap/partition metrics (e.g. Dice and an appropriate label-agreement metric).

### 7. Quality and clinical validation
- Define within-region functional homogeneity separately from ReHo.
- Define stability across folds/split-half/bootstrap and reproducibility across sites or pipelines only where those derivatives exist.
- ADOS: correlate only reliable, matched scores within ASD; harmonize module/scoring variants. If no valid matched scores or adequate N, report as unavailable/underpowered rather than inventing a result.

### 8. Required deliverables
- Cohort flow and separate ASD/Control manifests.
- Per-subject ReHo and fALFF NIfTI maps; group statistical maps and tables.
- SSAE fold metrics and out-of-fold predictions.
- Four XAI attribution maps and quantitative summaries.
- ROAR-vs-random curves and retraining tables.
- New atlas NIfTI; Schaefer/AAL/Brodmann comparison tables/maps.
- Homogeneity, stability and reproducibility tables/plots.
- ADOS association table/plot only if valid.
- Versioned code, configuration, logs and a reproducible output manifest.

## Evidence warning
The current supplied data do not contain the WSL 193-person manifest or 4D BOLD files, and the NYU ZIP contains only six ASD ROI time series/FC matrices with no controls. The plan can be corrected now, but missing scientific results cannot be generated or claimed from these files.
