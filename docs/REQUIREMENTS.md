# Requirements — professor's 12 points

**Scope rule:** preserve the approved proposal. Do not remove or replace ReHo, fALFF, SSAE+Softmax, XAI, ROAR, XAI-guided region definition, atlas comparisons, stability or conditional ADOS analysis.

| ID | Professor requirement | Proposal correction | Evidence status |
|---|---|---|---|
| R01 | Exact ASD/Control sample counts and separate data | Cohort flow, inclusion/exclusion and separate group manifests; no unsupported final N | WSL N=193 split/manifest missing; NYU 6/0 |
| R02 | ReHo KCC, 26-neighbourhood | Full voxelwise method and per-subject NIfTI maps | No code/maps |
| R03 | Voxelwise fALFF and group comparison | Full-spectrum denominator, unfiltered input and voxelwise group statistics | No code/maps; report's band-pass derivative is unsuitable for denominator |
| R04 | SSAE+Softmax | Specify one primary architecture and five-fold evaluation | No implementation; NYU Logistic Regression skipped |
| R05 | SHAP, IG, GradientSHAP, DeepLIFT | Explicitly define all four on the SSAE+Softmax model | No attribution outputs |
| R06 | ROAR vs random deletion | Progressive feature removal, retraining from scratch, random baseline | No ROAR outputs |
| R07 | XAI-based new brain regions | Spatial clustering of voxelwise attribution maps and labelled NIfTI | No new atlas |
| R08 | Schaefer/AAL/Brodmann comparison | Common-space atlas comparison with quantitative metrics | No comparison outputs |
| R09 | Homogeneity/stability/reproducibility | Define within-region homogeneity, split-half/bootstrap/fold/site reproducibility | No new-region validation outputs |
| R10 | ADOS association if valid | Conditional reliable-score association with module/scoring harmonization | Metadata-only; six NYU ASD cases have valid Module 3 scores |
| R11 | Voxelwise vs ROI levels | Separate ReHo/fALFF from ROI-FC and parcel homogeneity | Current report is ROI/parcel level, not voxelwise |
| R12 | Actual code/maps/tables/plots/numbers | Enumerated deliverables and output manifest | WSL tables absent; NYU ZIP only ROI/FC pilot |

## Sample count audit

| Filter | N | ASD | Control |
|---|---:|---:|---:|
| Full phenotype | 1,112 | 539 | 573 |
| Age 7–64 + FILE_ID + FD <=0.2 | 883 | 408 | 475 |
| FILE_ID + FD <=0.2, no age floor | 884 | 408 | 476 |
| Age <=12 + FILE_ID + FD <=0.2 | 234 | 110 | 124 |
| Child candidate + rater 2 OK | 217 | 102 | 115 |
| Child candidate + rater 3 OK | 233 | 110 | 123 |
| Child candidate + both raters OK | 216 | 102 | 114 |
| WSL report cohort | 193 | Unknown | Unknown |
| NYU processed BOLD | 6 | 6 | 0 |

All phenotype filters are metadata-only, not processed-scan counts. The WSL report's PCP quality_checked flag is not present in the supplied CSV.

## Non-negotiable scientific consistency
- ReHo is voxelwise KCC; parcel homogeneity is a different ROI/parcel measure.
- fALFF denominator must retain full-spectrum power; band-pass-only input is insufficient.
- The SSAE input representation must be explicit and compatible with the intended voxelwise XAI maps.
- All learned preprocessing, feature selection, SSAE fitting, attribution references and atlas construction must be fold-safe.
- No group comparison or classification can be inferred from NYU 6 ASD / 0 Control.
