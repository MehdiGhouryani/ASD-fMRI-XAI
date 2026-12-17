# Professor requirements audit — preserve the approved research scope

**Status:** deep review completed against the approved proposal, practical report, supplied source code, phenotype files and NYU results ZIP.  
**Decision rule:** retain the original research scope. Address only the professor's 12 requirements. Do not remove ReHo, fALFF, SSAE, XAI, ROAR, atlas redefinition, atlas comparison, stability or conditional ADOS analysis.  
**Proposal text:** not rewritten in this audit.

## 1. Sources inspected

- Approved proposal: 19-page PDF.
- Practical report: 35-page PDF.
- Supplied source: \`t1.py\`.
- Phenotype files: \`Pheno.csv\`, \`Phenotypic_V1_0b_preprocessed1.csv\`, \`phenotypic_youth.csv\`, \`phenotypic_NYU.csv\`, \`fmri_files_NYU.csv\`.
- \`ABIDE_NYU_results.zip\`: 86 files, 57,068,765 uncompressed bytes.
- Drive metadata for \`abide_t1.zip\`: 926,821,217 bytes. Raw download was rejected because it exceeds the connector's 256 MiB limit; archive contents were not inspected. The filename is not evidence of usable 4D BOLD data.
- Current GitHub main tree: documentation, aggregate audit scripts and tests only; no executable scientific pipeline for ReHo/fALFF, SSAE, XAI, ROAR or new parcellation.

## 2. Cohort reconciliation — critical blocker

### Phenotype metadata counts

| Filter | N | ASD | Control | Meaning |
|---|---:|---:|---:|---|
| Full \`Pheno.csv\` | 1,112 | 539 | 573 | Phenotype records |
| Age 7–64 | 1,111 | 539 | 572 | Age-filtered metadata |
| Age 7–64 + FILE_ID + FD <= 0.2 | 883 | 408 | 475 | Metadata candidate, not processed scans |
| FILE_ID + FD <= 0.2, no minimum age | 884 | 408 | 476 | Includes one control aged 6.47 |
| Age <= 12 + FILE_ID + FD <= 0.2 | 234 | 110 | 124 | Pediatric metadata candidate |
| Same child candidate + rater 2 OK | 217 | 102 | 115 | Metadata candidate |
| Same child candidate + rater 3 OK | 233 | 110 | 123 | Metadata candidate |
| Same child candidate + both raters OK | 216 | 102 | 114 | Metadata candidate |

The proposal's 884 (408/476) does not satisfy its stated minimum age of seven. A strict age 7–64 filter gives 883 (408/475). These remain metadata counts, not counts of processed BOLD scans.

### The report's N=193

The practical report describes a separate pediatric WSL cohort of 193 participants, selected using age <=12, FILE_ID, mean FD <=0.2 and PCP \`quality_checked=True\`. The supplied phenotype CSV does not contain a \`quality_checked\` column. The available rater filters produce 217, 233 or 216, not 193. The exact analyzed-subject manifest and ASD/control split are absent. Therefore the report's N=193 and group counts cannot be independently verified from supplied files.

### Separate NYU pilot — do not merge with WSL

The NYU phenotype file has 135 records (61 ASD, 74 controls). The results ZIP verifies:
- 193 T1 files discovered (structural T1, not 193 processed BOLD participants).
- 6 usable fMRI files, all ASD; 0 controls.
- 6 processed ROI time series, each 176 x 400.
- 6 raw Pearson FC matrices, each 400 x 400.
- One ASD mean FC matrix only.
- No control FC, group-difference matrix, two-group statistics or classification metrics.

The ZIP's \`overall_report.txt\` explicitly says classification was skipped because at least three successfully processed subjects per group were required. The number 193 in the WSL report and the 193 T1 files discovered in the NYU ZIP are different counts from different runs.

**Conclusion:** the final ASD/control sample split is not currently verifiable. Do not put 193, 234, 883 or 884 forward as the final processed BOLD sample without the corresponding analyzed-subject manifest.

## 3. Status of the professor's 12 requirements

| # | Requirement | Proposal status | Evidence / practical status | Required correction |
|---|---|---|---|---|
| 1 | Exact sample counts and separate ASD/Control data | Proposal says N=884 (408/476); age criterion conflicts with metadata. | WSL report says N=193 but split/manifest missing. NYU BOLD is 6 ASD/0 controls. | Correct sample-flow logic; document attrition at each filter; report exact final group counts only from a processed manifest; separate group manifests/files. |
| 2 | Voxelwise ReHo, KCC, 26-neighbourhood | ReHo is named but computation is not fully specified. | No ReHo code, NIfTI maps or numerical outputs. | Specify KCC calculation, 26 neighbours around the centre voxel (27-voxel local set), mask and per-subject NIfTI maps. |
| 3 | Voxelwise fALFF and group comparison | fALFF is defined briefly; acquisition/denominator details are insufficient. | No fALFF maps or group statistics. Reported WSL derivative is band-pass filtered at 0.01–0.1 Hz. | Specify low-frequency numerator and full-spectrum denominator; use data before band-pass filtering for the denominator; add voxelwise group model and multiple-comparison correction. |
| 4 | SSAE + Softmax | Methodology names SSAE + Softmax, but objective 3 still offers alternative CNN/graph models and dimensionality reduction is vague. | NYU script contains Logistic Regression only; it was skipped. No SSAE implementation or metrics. | Make SSAE + Softmax the single primary classifier; specify input features, architecture, pretraining/fine-tuning and five-fold evaluation. |
| 5 | SHAP, Integrated Gradients, GradientSHAP, DeepLIFT | Some are named; the required four are not consistently defined as the complete set. | No attribution outputs. | Explicitly specify all four, model target/class, background/reference data, fold-wise explanation and voxel/edge attribution mapping. |
| 6 | ROAR vs random deletion | ROAR is mentioned but protocol lacks enough detail. | No ROAR runs, curves or retrained models. | Rank features, remove increasing top-k fractions, retrain from scratch for every fraction, evaluate on the same masked test folds and compare with repeated random deletion. |
| 7 | XAI-guided new brain regions | New boundaries are an objective, but the clustering procedure is underspecified. | Only fixed Schaefer atlases are present; no new atlas. | Define how fold-wise XAI maps are aggregated, thresholded and spatially clustered into contiguous regions; generate a labelled NIfTI atlas. |
| 8 | Compare with Schaefer, AAL and Brodmann | Current methods mention AAL and Brodmann but omit an explicit Schaefer comparison. | No comparison outputs. | Add all three atlases and define common-space alignment and quantitative overlap/partition comparison. |
| 9 | Homogeneity, stability and reproducibility | Split-half, homogeneity, Dice and cross-pipeline terms appear, but operational definitions are incomplete. | No new-region stability/reproducibility outputs; only report-described parcel homogeneity for fixed Schaefer-200. | Define within-region homogeneity, split-half/bootstrap/fold stability and reproducibility metrics. Claim cross-pipeline replication only if multiple pipeline derivatives are actually available. |
| 10 | ADOS association if valid data exist | ADOS appears as an example in novelty, but no explicit analysis protocol is specified. | Pediatric metadata candidate has 82 reliable ADOS_TOTAL and 86 reliable ADOS-Gotham scores, all ASD. The 193-person manifest is unavailable. The six processed NYU ASD cases have reliable Module-3 scores, but n=6 is too small for a robust inferential claim. | Specify a conditional ASD-only association analysis after matching IDs and harmonizing module/scoring; mark unavailable or underpowered analyses as such. |
| 11 | Distinguish voxelwise from ROI analysis | Proposal mentions both, but does not sufficiently separate the pipelines and outputs. | WSL report describes Schaefer-200 ROI/parcel analysis; NYU ZIP is Schaefer-400 ROI analysis. Neither is voxelwise ReHo/fALFF. | Create separate method subsections: voxelwise ReHo/fALFF; ROI-level FC; parcel homogeneity; XAI-to-voxel parcellation. Never call parcel homogeneity ReHo. |
| 12 | Actual code, maps, tables, plots and numbers | Proposal describes methods but does not enumerate verifiable deliverables. | ZIP has only NYU ROI/FC pilot products and T1 QC; WSL A–F tables and manifest are absent. | Add a deliverables register and report only generated outputs: code/config, sample flow, subject maps, group maps, statistics, classifier metrics, XAI maps, ROAR curves, atlas NIfTI/comparisons and ADOS results if valid. |

## 4. Important methodological corrections inside the existing proposal

1. **Keep the title and research scope.** The current title already covers voxelwise BOLD analysis and XAI-guided region redefinition. The professor's 12-point list does not require replacing it.
2. **Do not conflate ReHo and parcel homogeneity.** ReHo is a voxelwise local KCC measure; parcel homogeneity is an ROI/parcel-level summary of correlations among voxel time series.
3. **Separate preprocessing streams.** ReHo and FC may use an explicitly defined filtered BOLD stream. fALFF must retain the full-spectrum information in its denominator; the reported 0.01–0.1 Hz band-pass derivative alone is insufficient.
4. **Clarify the model input.** The proposal must say whether SSAE receives voxelwise ReHo/fALFF maps, FC edges, or a defined multimodal vector. If XAI is to produce voxelwise maps, voxelwise inputs or an explicit projection from feature attributions to voxels are required.
5. **Prevent leakage.** Split by subject before fitting imputation, scaling, feature selection, SSAE pretraining, hyperparameter tuning, XAI background/reference selection or atlas learning. Keep each outer test fold untouched. Define the five-fold train/validation/test logic consistently.
6. **Keep XAI and ROAR paired to the same model.** Compute each required attribution for the trained SSAE+Softmax; use training-fold-derived references; ROAR must retrain from scratch after each deletion level.
7. **Do not claim cross-pipeline reproducibility from CPAC alone.** The practical report documents CPAC/PCP for the WSL analysis; DPARSF/CCS outputs are not present in the supplied evidence.
8. **Do not claim group inference from the NYU 6/0 pilot.** Its FC matrices are useful only as a technical extraction/integrity pilot.

## 5. Exact proposal sections to correct — no scope deletion

| Proposal section | Required edit |
|---|---|
| Page 1 — title/keywords | Keep title. Add/standardize KCC, fALFF, SSAE, Softmax, four required XAI methods, ROAR, atlas comparison and ADOS terminology in keywords where appropriate. |
| Pages 3–4 — problem statement and main question | Clarify the two voxelwise indices, the separate ROI connectivity analysis, model explanation and XAI-guided region definition. |
| Page 4 — significance | Tie the significance claims to the measurable outputs and validation plan; do not imply clinical readiness before external validation. |
| Pages 5–7 — literature review | Ensure method-specific support for ReHo/KCC, fALFF, SSAE, each required XAI method, ROAR, atlas comparison and reproducibility. |
| Page 7 — novelty | Preserve XAI-guided redefinition and ROAR; state the measurable novelty without claiming results in advance. |
| Pages 7–8 — general/specific objectives | Explicitly include ReHo, fALFF, SSAE+Softmax, four XAI methods, ROAR, clustering/new atlas, three-atlas comparison, stability and conditional ADOS. |
| Pages 8–9 — questions/hypotheses | Add testable questions for voxelwise group differences, classification, attribution validity, new-region quality/stability and ADOS association when available. Avoid asserting a winning method or a predetermined brain region. |
| Pages 9–10 — operational definitions | Correct ReHo/fALFF definitions; define KCC neighbourhood, SSAE+Softmax, attribution, ROAR, clustering, atlas overlap, homogeneity, stability and ADOS variables. |
| Pages 10–11 — methodology | Split voxelwise, ROI, classification, XAI/ROAR, parcellation/atlas comparison and clinical association into distinct stages. |
| Page 12 — variables and sample | Separate voxelwise features, ROI features, model output, atlas metrics and confounders. Reconcile 884 vs 883 vs report-only 193; do not invent final N. |
| Page 13 — tools/data collection | Keep only tools required by the specified methods; name the libraries for KCC/fALFF, SSAE, XAI, clustering and NIfTI outputs. |
| Pages 13–14 — execution/statistical analysis | Specify per-subject and group-level maps, voxelwise inference, five-fold model evaluation, ROAR, atlas metrics, stability and conditional ADOS analysis. |
| Page 15 — references | Add primary methodological references for each required operation and correct incomplete/mismatched citations. |
| Page 16 — timeline | Allocate explicit time for cohort audit, voxelwise maps, SSAE, XAI/ROAR, new atlas, validation and output packaging. |
| Repeated title/admin pages | Keep the approved title consistent; no title change is currently required. |

## 6. What the current files can and cannot support

### Verified now
- Phenotype metadata counts and the discrepancy in the 884/883 filters.
- NYU ZIP contents, six ASD-only BOLD cases, six ROI time series and six Pearson FC matrices.
- Reliable ADOS metadata for six NYU processed ASD cases (Module 3); this is only n=6.
- Static defects in the supplied \`t1.py\`.

### Report-described but not independently verified
- WSL N=193 pediatric cohort.
- Schaefer-200/Yeo-7 parcel homogeneity and FC.
- OLS/FDR, 5,000 within-site permutations and QC-FC.
- WSL result tables A–F, which are named in the report but absent from the supplied package.

### Not present in supplied outputs
- A verified 193-person manifest and ASD/control split.
- Usable 4D BOLD NIfTI for the WSL cohort.
- Voxelwise ReHo/fALFF maps.
- SSAE+Softmax code, weights or metrics.
- SHAP/IG/GradientSHAP/DeepLIFT maps.
- ROAR retraining results.
- New clustered atlas, Schaefer/AAL/Brodmann comparison or new-region stability metrics.
- ADOS association for the reported WSL cohort.

**Execution limit:** the supplied NYU ZIP contains one atlas NIfTI, not subject-level 4D BOLD NIfTI. The Drive file named \`abide_t1.zip\` is too large to inspect through the available file transfer limit and is not verified as BOLD. The current evidence package therefore cannot generate the professor's missing voxelwise and model results. Do not present those as completed.

## 7. Immediate next steps

1. Correct the proposal plan and repository documents to follow the 12 professor requirements only.
2. Define a reproducible cohort manifest and exact ASD/control sample flow from the existing files; if the 193-person manifest is absent, mark the final split unresolved.
3. Specify the exact ReHo/fALFF preprocessing streams and model feature representation before coding.
4. Prepare the pipeline modules and output contract, but do not claim a run until valid subject-level BOLD data and both groups are actually available.
5. After valid execution, produce a separate results package with code/config, maps, tables, plots and numeric summaries.

**No research objective is removed in this audit. No missing result is fabricated.**
