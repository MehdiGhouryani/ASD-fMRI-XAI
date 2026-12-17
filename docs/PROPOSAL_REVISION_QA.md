# Proposal revision QA — 18 December 2026

**Scope:** only the professor's 12 requirements. The approved title and the order of proposal sections 1–14 are preserved. No completed result or final sample size is invented.

## Cohort reconciliation

| Evidence source | ASD | Control | Interpretation |
|---|---:|---:|---|
| ABIDE-I phenotype records | 539 | 573 | 1,112 initial records |
| Age 7–64 + usable FILE_ID + mean FD ≤ 0.2 metadata filter | 408 | 475 | 883 candidate records; not the final processed cohort |
| Original proposal count | 408 | 476 | 884; one control has age 6.47 and fails a strict age ≥7 rule |
| WSL practical report | unknown | unknown | N=193 reported; group split cannot be independently confirmed |
| NYU ZIP structural T1 files | not inferable | not inferable | 193 T1 files; these are not 193 processed BOLD scans |
| NYU BOLD pilot | 6 | 0 | Six usable ASD BOLD cases; no control case |
| Final analysis cohort | pending | pending | Requires BOLD availability and completed QC |

## Scientific corrections in the revised research text

1. **ReHo:** KCC on the center voxel plus 26 neighbours; tie correction is explicit; only complete 3×3×3 neighbourhoods enter the output mask.
2. **fALFF:** 0.01–0.08 Hz numerator divided by the full common measurable spectrum; the fALFF stream is not band-pass filtered before its spectrum is calculated. A common Nyquist limit is used if TR differs.
3. **Classifier:** SSAE + Softmax is the primary model. The outer five-fold evaluation retains the 64% training / 16% validation / 20% test split.
4. **Leakage control:** feature selection, dimensionality reduction, imputation, scaling, confound/site adjustment, SSAE pretraining, hyperparameter selection, XAI baselines and atlas construction are fitted only within the training side of each fold. The outer test fold is not used for any selection.
5. **XAI:** SHAP, Integrated Gradients, GradientSHAP and DeepLIFT explain the same ASD-class score.
6. **ROAR:** deletion and retraining from scratch are compared with matched random deletion; feature ranking is evaluated per modality to prevent the largest feature block dominating.
7. **New atlas:** the voxel atlas is derived only from voxelwise ReHo/fALFF attributions. Functional-connectivity edge attributions remain at ROI/edge level. The XAI method is selected using inner validation only.
8. **Atlas comparison and reliability:** Schaefer, AAL and Brodmann comparisons; homogeneity, overlap, stability and reproducibility metrics.
9. **ADOS:** conditional on valid matched participant-level scores and adequate sample size.
10. **Outputs:** NIfTI maps, statistics, tables, plots, model files, out-of-fold predictions, ROAR curves and a labelled NIfTI atlas are specified as deliverables, not claimed as already produced.

## Critical methodological caution

A closely related ABIDE-I/SSAE/XAI article initially reported 98.2% accuracy. A 2026 methodological letter identified feature selection before cross-validation; the journal issued an expression of concern, and the article was retracted in November 2026 after reanalysis changed its central results. Its original performance and regional findings are **not** used as a benchmark or expected result here.

- Kurkin & Hramov (2026): https://doi.org/10.1016/j.eclinm.2026.104049
- eClinicalMedicine expression of concern (2026): https://doi.org/10.1016/j.eclinm.2026.104052
- Retraction notice (2026): https://doi.org/10.1016/j.eclinm.2026.104357

## Document and repository boundaries

- The revised Word/PDF is a research-text replacement, with sections 1–14 in the original order.
- University cover/admin/signature pages are intentionally not reconstructed; retain them unchanged from the approved original PDF.
- No participant-level imaging, phenotype records, personal student details, or unsupported results are added to this public repository.
- Final sample counts and group comparisons remain pending actual BOLD processing and QC.
