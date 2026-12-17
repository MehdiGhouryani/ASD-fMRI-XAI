# Proposal readiness review — evidence-first revision

Updated: 2026-12-18. All files supplied in this conversation have been reviewed. No additional source files are assumed to be available. The final proposal has not been rewritten.

## Executive decision

The materials describe two different fMRI runs and they must not be merged:

1. **Primary candidate:** a multi-site WSL analysis of 193 children under 12 using Schaefer-200/Yeo-7, described in the practical report. Its underlying cohort manifest, group split and result tables were not supplied; these methods and outcomes are report-only, not independently validated.
2. **Separate NYU pilot:** the supplied ZIP contains six processed fMRI cases, all ASD and zero controls, using Schaefer-400. Its time series and Pearson FC matrices are verifiable, but it cannot support a two-group comparison or classification.

The most defensible proposal direction is a narrower atlas-based resting-state connectivity study based on the **reported multi-site Schaefer-200 work**, with the NYU ZIP treated only as a separate technical pilot. This removes the original XAI/deep-learning/voxelwise novelty and requires supervisor approval. It must not claim validated group effects until the missing multi-site tables are independently checked.

## Files reviewed

- Approved proposal PDF (19 pages) and practical report PDF (35 pages).
- Pheno.csv and duplicate Phenotypic_V1_0b_preprocessed1.csv (identical SHA-256).
- phenotypic_youth.csv, phenotypic_NYU.csv and fmri_files_NYU.csv.
- Supplied t1.py and ABIDE_NYU_results.zip (86 files; 57,068,765 uncompressed bytes).
- Metadata for the separate Drive file abide_t1.zip (926,821,217 bytes); contents were not inspected and it is not evidence of usable BOLD data.

## 1. Cohort reconciliation

| Source / filter | N | ASD | Control |
|---|---:|---:|---:|
| Full Pheno.csv | 1,112 | 539 | 573 |
| Age 7–64 | 1,111 | 539 | 572 |
| Age 7–64 + FILE_ID + mean FD <=0.2 | 883 | 408 | 475 |
| FILE_ID + mean FD <=0.2, no minimum age | 884 | 408 | 476 |
| Age <=12 + FILE_ID + mean FD <=0.2 | 234 | 110 | 124 |
| Same child candidate + rater 2 = OK | 217 | 102 | 115 |
| Same child candidate + rater 3 = OK | 233 | 110 | 123 |
| Same child candidate + both raters = OK | 216 | 102 | 114 |

The proposal's 884 (408/476) is reproduced only when the minimum age of seven is not enforced; the additional participant is a control aged 6.47. Enforcing age 7–64 gives 883 (408/475).

The report says 193 children were selected using age <=12, FILE_ID, FD <=0.2 and PCP quality_checked=True. The supplied phenotype CSV has no explicit quality_checked column. The first three filters give 234; available rater-OK variants give 217, 233 or 216, not 193. Therefore the report's 193 cannot be independently reproduced, and its exact ASD/control split is unavailable.

Other phenotype files: phenotypic_youth.csv = 770 (380/390); phenotypic_NYU.csv = 135 (61/74). These are phenotype counts, not usable processed BOLD counts.

## 2. What the multi-site practical report says was done

The report describes a separate WSL multi-site pipeline on 193 children:
- CPAC/PCP preprocessed resting-state BOLD in MNI152; band-pass 0.01–0.1 Hz; GSR disabled.
- Schaefer-200 cortical atlas and seven Yeo networks.
- ROI time-series extraction and parcel homogeneity.
- Pearson FC, Fisher r-to-z and 28 network measures (7 within-network, 21 between-network).
- OLS with group, age, sex, mean FD and site; FDR correction.
- 5,000 within-site permutations with max-|t| correction for the 28 network measures.
- QC-FC over 19,900 unique edges and sensitivity analyses described for GSR and FD <=0.15.

The report names demographics.csv, site_table.csv, A_network_fc.csv, B_parcel_homogeneity.csv, C_global_measures.csv, D_edge_fc.csv, E_network_permutation.csv and F_qcfc.csv. None of these multi-site result tables or the exact 193-person manifest is present in the supplied files or NYU ZIP. The reported methods and the ~69% QC-FC figure at raw p<0.05 are report-only claims. Do not copy p-values, effect sizes or significance into the proposal as verified results.

The WSL multi-site run and NYU Schaefer-400 run are different cohorts, atlases and execution environments. Never pool their subjects, matrices or counts.

## 3. NYU implementation and output audit

Verified products:
- 6 ROI time-series arrays, each 176×400, finite with no NaN.
- 6 individual 400×400 raw Pearson FC matrices.
- One ASD mean FC matrix only.
- Schaefer-400/Yeo-7 atlas, ROI labels, voxel counts, T1 QC table and T1 preview images.
- Mean absolute r across all six subjects and 79,800 unique edges per subject: 0.24718 (descriptive only).

Not present: control FC, group-difference matrices, edgewise group statistics, classifier metrics, ReHo/fALFF maps, SSAE, XAI, ROAR, a new atlas, AAL/Brodmann comparison or ADOS association.

The ZIP's overall_report.txt explicitly says classification was skipped because at least three processed cases per group were required. Therefore Logistic Regression was coded but not executed in this run. The report's later descriptions of NYU classifier metrics and edgewise group tests conflict with the actual ZIP inventory and the six-versus-zero group count.

The NYU script uses zscore_sample. Its temporal-variability statistic is sample SD of already standardized ROI series and is approximately one by construction; it is not an independent physiological result.

## 4. Code review

The supplied t1.py is not runnable as provided:
- write_excel_optional has an empty except block.
- The atlas warning contains an unterminated f-string.
- report_text is referenced but not defined.
- RESULTS is not explicitly created before the first writes.
- The ZIP may have been produced by another notebook/script version; do not assume the uploaded source generated it.

The NYU extraction script uses raw Pearson r, does not specify TR, temporal filter, motion/confound regressors or sample mask at extraction time, and uses filename matching without deterministic derivative provenance. T1 QC is structural QC, not BOLD QC. Its Logistic Regression pipeline does place imputation, scaling and feature selection inside CV, which is positive fold hygiene, but the run skipped classification entirely.

## 5. Direct response to the supervisor's 12 points

| Point | Evidence status | Proposal disposition |
|---|---|---|
| Sample counts / ASD-control split | 193 total reported; group split unavailable. NYU BOLD is 6/0. | Do not invent split. |
| ReHo, voxelwise KCC | No maps or code/output. | Remove; do not substitute parcel homogeneity. |
| fALFF | No maps or code/output; multi-site derivative described as band-pass. | Remove; filtered data cannot establish the total-spectrum denominator. |
| SSAE + Softmax | No implementation or metrics. | Remove unless new execution is authorized. |
| SHAP, IG, GradientSHAP, DeepLIFT | No attribution outputs. | Remove unless new execution is authorized. |
| ROAR | No retraining or random-baseline outputs. | Remove unless new execution is authorized. |
| XAI-guided new regions | Only fixed Schaefer atlases evidenced. | Remove new-boundary claim. |
| Schaefer/AAL/Brodmann comparison | No comparison outputs. | Remove. |
| New-region stability | No new atlas or stability results. | Remove. |
| ADOS association | Fields exist; no matched 193 manifest or association analysis. | Exclude as primary objective. |
| Voxelwise vs ROI | Primary report pipeline is ROI/parcel-based. | State clearly: parcel homogeneity and FC are not voxelwise ReHo/fALFF. |
| Actual tables/maps | NYU integrity outputs exist; multi-site tables absent. | Do not claim unavailable statistics or figures. |

## 6. Recommended revised proposal scope

**Candidate Persian title**

تحلیل چندمرکزی اتصال عملکردی و همگنی درون‌ناحیه‌ای قشر مغز در کودکان مبتلا به اختلال طیف اوتیسم و کودکان دارای رشد معمول بر اساس داده‌های rs-fMRI پایگاه ABIDE-I

**Candidate English title**

Multisite Analysis of Cortical Functional Connectivity and Parcel Homogeneity in Children with Autism Spectrum Disorder and Typically Developing Controls Using ABIDE-I Resting-State fMRI

**General objective:** Compare cortical resting-state functional connectivity and within-parcel homogeneity between children with ASD and typically developing controls using the reported Schaefer-200/Yeo-7 multi-site pipeline.

**Specific objectives, conditional on acceptance of the multi-site cohort and methods:**
1. Define the under-12 ABIDE-I cohort and document inclusion/QC criteria.
2. Extract cortical ROI BOLD time series using Schaefer-200.
3. Quantify parcel homogeneity.
4. Calculate Pearson FC, Fisher-Z and within/between-network summaries.
5. Describe group differences with OLS and site-aware permutation procedures using the covariates and correction families documented in the report.
6. Assess motion-connectivity relationships and reported GSR/FD sensitivity analyses only where outputs exist.

Remove from the core proposal: voxelwise ReHo/fALFF, SSAE + Softmax, SHAP/IG/GradientSHAP/DeepLIFT/LIME, ROAR, XAI-guided re-parcellation, AAL/Brodmann comparison and primary ADOS association. Keep FreeSurfer structural analysis and Intrinsic Ignition out of the main workflow; the report treats Intrinsic Ignition as next-step design, and the supervisor asked to exclude unrelated structural/dynamic branches.

This is a material reduction from the approved proposal and requires supervisor approval. It does not satisfy the original request to implement ReHo/fALFF/SSAE/XAI/ROAR.

## 7. Exact proposal sections to revise

| Section | Pages | Action |
|---|---:|---|
| Persian/English title and keywords | 1 | Remove XAI and voxelwise redefinition; name resting-state FC and parcel analysis. |
| Problem and central question | 3–4 | Focus on multisite ASD/control connectivity and cortical parcel homogeneity. |
| Importance and rationale | 4 | Remove unsupported diagnostic-utility claims. |
| Literature review | 5–7 | Retain ABIDE, FC, Schaefer/Yeo and motion/QC; remove unsupported deep-learning novelty narrative. |
| Novelty | 7 | Reframe as a reproducible multisite ROI/network analysis; no new atlas or algorithm claim. |
| General/specific objectives | 7–8 | Limit to cohort/QC, ROI series, parcel homogeneity, FC and documented group statistics. |
| Questions/hypotheses | 8–9 | Use nondirectional FC/homogeneity questions; remove XAI superiority and new-atlas hypotheses. |
| Operational definitions | 9–10 | Define ROI series, parcel homogeneity, Pearson/Fisher-Z FC and covariates. Distinguish from voxelwise ReHo. |
| Population/sample | 12 | Replace 7–64/884 with reported under-12 cohort; disclose N=193 is not independently verified and group split unavailable. |
| Methods/analysis | 10–14 | Describe Schaefer-200/Yeo-7 and reported statistics; no claims for missing methods. |
| Ethics, references and schedule | 14–19 | Retain secondary-data ethics; align references, workflow diagram and timeline. |

## 8. Readiness and hard limitation

The evidence review and revision map are ready. A defensible draft can be prepared around the report-described multi-site Schaefer-200 work, with NYU clearly separated as a six-case technical pilot.

Two facts cannot be repaired by wording:
1. The 193-person cohort's ASD/control split is absent from all supplied files.
2. The multi-site result tables and manifest are absent, so its numerical group findings cannot be independently verified.

If exact group counts and verified inferential results are mandatory, the current evidence package cannot satisfy that requirement. Do not substitute the 234 metadata candidates or the six-case NYU pilot for the reported 193-person cohort. Do not invent counts or p-values.

**No full proposal text has been rewritten yet.** The next step is approval of the reduced Schaefer-200 multi-site scope and acceptance of the explicit evidence limitations.