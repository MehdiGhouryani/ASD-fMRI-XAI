# Roadmap — professor's 12 requirements

**Scope:** preserve the approved proposal and address only the professor's 12 points. Use only already supplied files; do not request unavailable files or invent results.

| Phase | Work | Exit condition | State |
|---|---|---|---|
| P0 | Audit proposal, report, source code, phenotype files and ZIP | Evidence inventory and limitations | Complete |
| P1 | Reconcile cohort and distinguish WSL/NYU runs | Exact counts separated into verified, report-only and metadata-only | Complete; WSL manifest missing |
| P2 | Translate professor's 12 points into proposal edits | Detailed correction matrix without scope deletion | Complete |
| P3 | Specify methods precisely: ReHo/fALFF, SSAE, XAI, ROAR, clustering, atlas validation, ADOS | Reproducible protocol and feature/data definitions | Next |
| P4 | Implement analysis modules and synthetic/unit tests | Code for each required stage | Not started |
| P5 | Execute on valid subject-level BOLD with both groups | Processed manifest, maps, tables and actual numeric results | Blocked by current data package |
| P6 | Package results and correct proposal text | All claims backed by code and outputs | Pending |

## Required analysis modules
1. Cohort manifest and separate ASD/Control inventories.
2. Voxelwise ReHo (KCC, 26 neighbours) and fALFF (full-spectrum denominator).
3. Separate ROI-FC and parcel-homogeneity branch.
4. SSAE pretraining/fine-tuning + Softmax, five-fold CV and leakage prevention.
5. SHAP, Integrated Gradients, GradientSHAP and DeepLIFT.
6. ROAR with retraining from scratch and random deletion baseline.
7. Spatial clustering of XAI maps and new labelled NIfTI atlas.
8. Comparison with Schaefer, AAL and Brodmann.
9. Homogeneity, split-half/bootstrap/fold/site stability and reproducibility.
10. ADOS association only for valid matched/reliable scores.

## Stop conditions
- Do not claim N=193 as verified or invent its group split.
- Do not use NYU 6 ASD/0 Control for group inference or classifier metrics.
- Do not call parcel homogeneity ReHo.
- Do not calculate fALFF from band-pass-only data.
- Do not claim missing maps, model metrics, XAI, ROAR or atlas outputs.
- Do not commit raw or participant-level data to public GitHub.
