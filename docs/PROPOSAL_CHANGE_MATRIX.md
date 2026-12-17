# Proposal change matrix — exact section-by-section revision

**Decision state: recommended scope only; not yet approved by the supervisor.**  
**Draft state: no proposal text has been rewritten.**  
**Evidence rule: distinguish verified NYU outputs, WSL report-only claims, and phenotype-only eligibility counts.**

## 1. Recommended replacement title

**Persian**

تحلیل چندمرکزی اتصال عملکردی و همگنی درون‌پارسل‌های قشری در کودکان مبتلا به اختلال طیف اوتیسم و کودکان دارای رشد معمول با استفاده از داده‌های rs-fMRI پایگاه ABIDE-I

**English**

Multisite Analysis of Resting-State Functional Connectivity and Cortical Parcel Homogeneity in Children with Autism Spectrum Disorder and Typically Developing Controls Using ABIDE-I

This is a candidate for the reduced scope, not an approved replacement.

## 2. Evidence that determines the revision

| Evidence source | What it establishes | What it does not establish |
|---|---|---|
| Original approved proposal | Approved scope includes voxelwise ReHo/fALFF, SSAE + Softmax, XAI, ROAR and XAI-guided parcellation. | That any of these methods were executed. |
| Practical report — WSL multisite run | Describes 193 children with AGE_AT_SCAN <=12, Schaefer-200/Yeo-7, parcel homogeneity, FC, OLS, FDR, within-site permutation and QC-FC. | The exact analyzed-subject manifest, ASD/control split, source code and A–F output tables are not supplied. These are report-only claims. |
| NYU results ZIP | Verifies 6 processed fMRI cases (6 ASD, 0 controls), 6 time-series arrays (176×400), 6 raw Pearson FC matrices (400×400), and an ASD mean FC matrix. | Any two-group comparison, classifier performance, ReHo/fALFF, XAI, ROAR or new atlas. |
| Phenotype metadata | Gives aggregate metadata counts and possible eligibility scenarios. | That a scan exists, was processed, passed image-level QC or belongs to the reported 193-person cohort. |

### Cohort numbers — do not mix these populations

| Population/filter | N | ASD | Control | Evidence status |
|---|---:|---:|---:|---|
| Full Pheno.csv | 1,112 | 539 | 573 | Verified phenotype metadata |
| Age 7–64 | 1,111 | 539 | 572 | Metadata filter |
| Age 7–64 + FILE_ID + FD <= 0.2 | 883 | 408 | 475 | Metadata filter, not processed scans |
| FILE_ID + FD <= 0.2, no minimum age | 884 | 408 | 476 | Metadata filter; includes one control aged 6.47 |
| Age <= 12 + FILE_ID + FD <= 0.2 | 234 | 110 | 124 | Metadata candidate only |
| Same child candidate + rater 2 OK | 217 | 102 | 115 | Metadata candidate only |
| Same child candidate + rater 3 OK | 233 | 110 | 123 | Metadata candidate only |
| Same child candidate + both raters OK | 216 | 102 | 114 | Metadata candidate only |
| WSL multisite cohort | 193 | Unknown | Unknown | Report-reported; not independently reproducible |
| NYU phenotype subset | 135 | 61 | 74 | Phenotype records, not processed BOLD |
| NYU processed BOLD | 6 | 6 | 0 | Verified ZIP output |

The supplied phenotype CSV does not contain the PCP query flag quality_checked=True. Rater flags are not interchangeable with that flag. Do not replace the reported WSL N=193 with 234, 217, 233, 216, 883 or 884. Do not combine the WSL and NYU runs.

The metadata contains 20 distinct SITE_ID labels, while the report describes 17 centers. The mapping/counting convention should be clarified before stating the final number of sites.

## 3. Exact changes by proposal section

| Proposal section | Current approved content | Planned correction | Decision |
|---|---|---|---|
| Page 1 — Persian/English title | Voxelwise BOLD maps and XAI-based brain-region redefinition | Replace with multisite resting-state FC and cortical parcel homogeneity | Rewrite |
| Page 1 — keywords | Voxelwise mapping, functional parcellation, XAI, deep learning | ABIDE-I, rs-fMRI, BOLD, ASD, FC, Schaefer-200, Yeo-7, parcel homogeneity, multisite QC | Rewrite |
| Pages 3–4 — problem statement | Fixed-atlas limitations, black-box deep learning, missing XAI-guided voxelwise parcellation | Reframe around multisite ASD/control differences in cortical FC and parcel homogeneity, with age, motion and site as confounders | Rewrite |
| Page 4 — significance | Claims of objective diagnosis, CAD, screening and treatment guidance | Limit claims to group-level neuroimaging research; no diagnostic or clinical utility claim without validated prediction and external validation | Rewrite |
| Pages 5–7 — literature review | ABIDE, voxelwise indices, deep learning, XAI and dynamic connectivity | Organize around ABIDE-I, resting-state FC in ASD, cortical parcellation, parcel homogeneity, multisite effects and motion QC | Rewrite/selectively retain |
| Page 7 — novelty | New ASD-specific atlas, XAI/ROAR validation and cross-pipeline consistency | Describe only a cautious contribution: joint ROI/network FC and parcel-homogeneity analysis with multisite and motion adjustment | Rewrite; supervisor approval |
| Pages 7–8 — objectives | Voxelwise maps, deep classifier, XAI ranking, new boundaries and atlas comparisons | Cohort/QC, Schaefer-200 ROI extraction, parcel homogeneity, FC/Fisher-Z, network summaries and documented group-level statistics | Rewrite |
| Pages 8–9 — questions | XAI ranking, new atlas benefit and named brain-region agreement | Ask whether network FC and parcel homogeneity differ between ASD and TD after covariate adjustment, and how robust the measures are to motion/site effects | Rewrite |
| Pages 8–9 — hypotheses | XAI superiority, new-atlas benefit and diagnostic accuracy | Use non-directional group-difference hypotheses; do not predict a winning XAI method or diagnostic performance | Rewrite |
| Pages 9–10 — definitions | ReHo, fALFF, XAI, attribution maps and learned parcellation | Define ROI time series, Pearson FC, Fisher-Z, parcel homogeneity, Yeo network summaries, mean FD and site | Rewrite |
| Pages 10–11 — methodology | Multiple preprocessing pipelines, voxelwise indices, InfoMap/spectral clustering, SSAE, XAI and ROAR | Describe only the report-described CPAC/PCP Schaefer-200/Yeo-7 ROI/network workflow; clearly mark report-only details | Rewrite |
| Page 12 — variables | Voxelwise BOLD, ReHo/fALFF, XAI features, latent deep features and new atlas | Group label as predictor; FC and parcel homogeneity as outcomes; age, sex, FD and site as covariates | Rewrite |
| Page 12 — population/sample | ABIDE-I age 7–64; N=884 (408/476) | Pediatric subset with age <=12 as described in the report; final processed N and group split remain unverified | Rewrite; no invented N |
| Page 13 — software/resources | PyTorch, Captum, SHAP/LIME, GPU and graph parcellation tools | Retain only software needed for the documented ROI/FC/statistical workflow; remove unused deep-learning/XAI/GPU requirements | Rewrite |
| Page 13 — execution steps | ReHo/fALFF, SSAE, XAI, ROAR and XAI-guided new atlas | Cohort/QC, ROI time series, parcel homogeneity, FC, network summaries and group statistics | Rewrite |
| Page 14 — statistical analysis | Classification metrics, ROAR curves, atlas Dice/Silhouette and Wilcoxon/permutation tests | OLS, documented FDR families, 5,000 within-site permutations for the 28 network metrics, and QC-FC; sensitivity analyses only if their outputs exist | Rewrite |
| Page 14 — ethics | Secondary ABIDE data, de-identification and local ethics review if required | Retain; verify local committee requirements and data-use terms | Retain/update |
| Page 15 — references | References spanning all original methods | Keep sources directly supporting ABIDE, FC, Schaefer/Yeo, parcel homogeneity and multisite QC; remove or replace unused-method citations | Review |
| Page 16 — timeline | Eight stages covering the original broad pipeline | Replan around cohort/QC, ROI analysis, FC/homogeneity, statistics, validation and writing | Rewrite |
| Page 16 — repeated title | Original title repeated in administrative form | Update consistently after approval | Rewrite |
| Pages 2, 17–19 — administrative forms | Student, supervisor, ethics and institutional forms | Do not alter unrelated administrative content; update only repeated research title where required | Mostly retain |

## 4. Exact methods to retain in the reduced-scope candidate

These are methods described in the WSL report. They are **not independently validated** because the manifest, source code and A–F result tables are absent.

1. **Cohort/QC:** ABIDE-I pediatric subset; age <=12, FILE_ID availability, mean FD <=0.2 and PCP quality screening as described in the report. The exact final manifest and group counts are unknown.
2. **Preprocessing:** CPAC/PCP derivatives in MNI152; report describes a 0.01–0.1 Hz band-pass and GSR disabled for the main analysis. Do not claim DPARSF/CCS cross-pipeline analysis without evidence.
3. **Parcellation:** Schaefer-200 cortical atlas, assigned to seven Yeo networks. This is a fixed atlas, not a newly learned ASD-specific atlas.
4. **Parcel homogeneity:** mean pairwise Pearson correlation among voxel time series within each parcel, as described in the report. This is a parcel-level summary derived from voxel signals; it is not voxelwise ReHo/KCC.
5. **Functional connectivity:** Pearson correlation between ROI time series, Fisher r-to-z transformation and 28 Yeo summaries (7 within-network, 21 between-network). The report also describes 19,900 unique edges for the 200-ROI matrix.
6. **Group statistics:** OLS with group, age, sex, mean FD and site indicators; FDR correction across the reported test families.
7. **Permutation:** 5,000 within-site label permutations with max-|t| correction for the 28 network-level measures. Do not describe this as permutation testing of every edge unless separately evidenced.
8. **Motion QC:** QC-FC across 19,900 edges; GSR and FD <=0.15 sensitivity analyses are report-described and require actual outputs before being presented as validated findings.

## 5. Methods/claims to remove from the reduced-scope candidate

These methods are absent from the supplied verified outputs. Their removal from the approved proposal is a substantive change and requires supervisor approval.

- Voxelwise ReHo using KCC and 26-neighbourhood.
- Voxelwise fALFF. The reported CPAC derivative is band-pass filtered at 0.01–0.1 Hz; it does not establish the full-spectrum denominator required for a valid fALFF calculation.
- SSAE pretraining and Softmax classification.
- Logistic Regression performance claims for NYU. It was coded in the described script but the ZIP says classification was skipped.
- SHAP, Integrated Gradients, GradientSHAP, DeepLIFT and LIME attribution results.
- ROAR deletion/retraining experiments and random-baseline comparisons.
- XAI-guided voxel clustering, new parcellation boundaries and ASD-specific atlas.
- AAL/Brodmann atlas comparison, Dice/Silhouette comparisons and new-region stability/reproducibility claims.
- Primary ADOS association. The supplied metadata does not link a verified ADOS cohort to the reported 193 participants; reliable scores in the simple child candidate are ASD-only and modules/scoring variants require harmonization.
- FreeSurfer structural analysis and Intrinsic Ignition from the core research workflow.

## 6. Required wording for sample size and results

Use wording equivalent to:

“The practical report describes a 193-participant pediatric multisite cohort. However, the analyzed-subject manifest and ASD/control breakdown are unavailable in the supplied evidence package. The final analytic sample and group counts therefore cannot be independently confirmed.”

Do not write:
- “The final sample consisted of 193 participants, including X ASD and Y controls” without the manifest.
- “884 participants were processed” based on phenotype metadata.
- Any NYU group comparison or classifier accuracy from the six-case 6/0 BOLD pilot.
- Any p-value, effect size, significant brain region or diagnostic performance that is not present in an actual verified output table.

## 7. Scope decision gate

**Recommended path:** submit the reduced Schaefer-200/Yeo-7 FC + parcel-homogeneity scope to the supervisor for approval. This is the closest match to the report-described WSL work, but its cohort and numeric findings remain report-only.

**If the supervisor requires the original ReHo/fALFF + SSAE + XAI + ROAR + new-atlas objectives:** the current evidence package does not demonstrate completion. Those objectives cannot be represented as executed or validated. Completing them would require new data access and new runs, which are outside the current available-data constraint.

**If the supervisor requires verified group counts and inferential results:** the supplied package is insufficient. A wording change cannot repair the missing cohort manifest and output tables.

**NYU-only fallback:** the six-case ASD-only output can be described as a technical FC pilot; it cannot support an ASD/control comparative thesis or classifier evaluation.

## 8. Acceptance criteria before final proposal text

- Supervisor explicitly approves the reduced scope.
- The proposal no longer mixes voxelwise ReHo/fALFF with ROI-level parcel homogeneity.
- The population section does not claim an unverified final N or group split.
- The methods describe only the retained Schaefer-200/Yeo-7 workflow.
- No diagnostic, classifier, XAI, ROAR or new-atlas results are claimed.
- Every method and claim is labeled as verified, report-described or planned.
- The title, objectives, questions, hypotheses, variables, statistics, references and timeline are mutually consistent.
