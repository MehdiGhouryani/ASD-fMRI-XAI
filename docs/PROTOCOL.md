# Scientific protocol and decision log

This is a draft decision register, not an approved protocol.

| Decision | Current position | Status |
|---|---|---|
| D01 Cohort | Full multi-site ABIDE-I is the default target consistent with proposal; NYU may be a pilot. Do not force N=884 by changing QC. | Proposed; audit required |
| D02 QC | Use documented FD criterion <=0.2 mm, verify exact definition, age eligibility, PCP quality flags, usable 4D scans, TR, masks and spatial geometry. | Source-derived; details open |
| D03 Inputs | Use correctly identified preprocessed BOLD in common MNI space; retain appropriate separate unfiltered derivative for fALFF; avoid duplicate preprocessing. | Verify availability |
| D04 ReHo | Kendall's coefficient of concordance on 27-voxel neighborhoods; define tie handling, mask boundaries, smoothing order and invalid series policy. | Specification pending |
| D05 fALFF | Proposal describes low-frequency-to-total spectral power; distinguish power from amplitude conventions in original literature, resolve frequency band, denominator, DC/Nyquist and nuisance processing before coding. | Requires source review |
| D06 Features | Separate voxel maps and ROI FC/homogeneity. Keep explicit mapping to voxels; design scalable representation for SSAE. | Open |
| D07 CV | Proposal specifies 5 folds: 64% train, 16% validation, 20% test. Fit preprocessing/selection/pretraining only on training split. Include site-aware sensitivity evaluation and control duplicate subjects. | Source-derived; design pending |
| D08 XAI | Minimum SHAP, IG, GradientSHAP, DeepLIFT; LIME appears in proposal and should be resolved, not silently omitted. | Open |
| D09 ROAR | Matched removal fractions (proposal spans 1–99%), random baseline, fixed splits/seeds, ranking and masking protocol defined without held-out label leakage, model trained afresh. | Design pending |
| D10 Parcellation | Derive group maps and XAI-guided boundaries from spatially constrained functional features; compare on common support. Learn any atlas used for classifier evaluation only inside training folds. | Design pending |
| D11 Confounders | Age, sex, site, motion and FIQ where valid; preserve distinctions between group inference and prediction. Define missingness and statistical controls a priori. | Design pending |
| D12 Reproducibility | Compare CPAC, DPARSF and CCS on matched subjects when usable; distinguish pipeline stability from test-retest repeatability. | Availability pending |
| D13 Clinical | Analyze valid ADOS measures among ASD participants; document module/score comparability and missingness. | Conditional |
| D14 Scope | Structural FreeSurfer analysis and Intrinsic Ignition are out of core scope; do not remove anatomy-dependent preprocessing needed for functional work. | Proposed |
| D15 Claims | No prespecified accuracy target treated as achieved; report actual results even if null or below expectations. | Working rule |

## Revision workflow
For each requirement ID record: source section, existing wording/method, issue, replacement wording, rationale, approval state and evidence ID if applicable. Retain the source proposal externally. Material changes to cohort, aims or methodology require approval.

## Literature to verify before implementation
ABIDE-I/PCP derivative and QC documentation; original ReHo and fALFF definitions; SSAE training and sparsity; XAI method documentation and original ROAR protocol; atlas releases and parcellation validation metrics. Record exact citations and versions when verified. This register does not claim that verification is complete.
