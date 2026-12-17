# Scientific protocol and decision log

This is a draft decision register, not an approved protocol.

| Decision | Current position | Status |
|---|---|---|
| D01 Cohort | Full multi-site ABIDE-I is the default target consistent with proposal; NYU may be a pilot. The 884/408/476 target conflicts with age >=7: the supplied phenotype file gives 883/408/475 with age 7–64, and 884/408/476 only if one 6.47-year-old control is included. | Supervisor decision required |
| D02 QC | Use documented FD criterion <=0.2 mm; verify exact definition, age eligibility, PCP quality flags, usable 4D scans, TR, masks and spatial geometry. | Source-derived; details open |
| D03 Inputs | Use correctly identified preprocessed BOLD in common MNI space; retain appropriate separate unfiltered derivative for fALFF. | Verify availability |
| D04 ReHo | Kendall's coefficient of concordance on 27-voxel neighborhoods; define tie handling, mask boundaries and invalid series policy. | Specification pending |
| D05 fALFF | Define low-frequency band, total-spectrum denominator, power/amplitude convention, DC/Nyquist treatment and nuisance processing. | Requires source review |
| D06 Features | Separate voxel maps and ROI FC/homogeneity. Keep explicit mapping to voxels; design scalable representation for SSAE. | Open |
| D07 CV | Five folds with 64% train, 16% validation, 20% test; fit all learned transforms on training only. | Design pending |
| D08 XAI | Minimum SHAP, IG, GradientSHAP, DeepLIFT; LIME appears in proposal and must be resolved. | Open |
| D09 ROAR | Matched removal fractions, random baseline, fixed splits/seeds, from-scratch retraining. | Design pending |
| D10 Parcellation | Derive group maps and XAI-guided boundaries from spatially constrained functional features; compare on common support. | Design pending |
| D11 Confounders | Age, sex, site, motion and FIQ where valid; define missingness and controls a priori. | Design pending |
| D12 Reproducibility | Compare CPAC, DPARSF and CCS on matched subjects when usable; distinguish pipeline stability from test-retest repeatability. | Availability pending |
| D13 Clinical | Analyze valid ADOS measures among eligible ASD participants. | Conditional |
| D14 Scope | Structural FreeSurfer analysis and Intrinsic Ignition are out of core scope unless approved. | Proposed |
| D15 Claims | Never treat a target accuracy as achieved; report actual results, including null findings. | Working rule |

## Preliminary archive findings
The supplied NYU ZIP contains 135 phenotype records (61 ASD, 74 controls), but only six fMRI scans were processed and all six are ASD. The 125-entry inventory reports 119 missing paths and six filename-only matches. This subset is a pilot, not evidence for the planned multi-site cohort. See reports/audits/preliminary_archive_audit.md.

## Cohort audit
The supplied Pheno.csv contains 1,112 records (539 ASD, 573 controls). The proposal's 884 / 408 / 476 sample is reproduced by filename-present plus FD <=0.2 without a minimum-age filter. Enforcing the stated age range 7–64 yields 883 / 408 / 475 because one eligible control is aged 6.47. See reports/audits/phenotype_cohort_audit.md. FILE_ID presence is not proof of actual NIfTI availability.

## Revision workflow
For each requirement, record source section, existing wording/method, issue, replacement wording, rationale, approval state and evidence ID. Retain the source proposal externally. Material changes to cohort, aims or methods require approval.

## Literature to verify before implementation
ABIDE-I/PCP derivative and QC documentation; original ReHo and fALFF definitions; SSAE training and sparsity; XAI method documentation and original ROAR protocol; atlas releases and validation metrics. Record exact citations and versions when verified.
