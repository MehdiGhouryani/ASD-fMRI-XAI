# Revision requirements

Source hierarchy: approved proposal, explicit revision requests, then prior implementation/report. Prior report claims are not evidence of successful execution.

| ID | Required correction | Acceptance evidence |
|---|---|---|
| R01 | Resolve ABIDE-I target (planned 884: 408 ASD/476 control; age range 7–64) vs child-only and NYU analyses; no unjustified population changes. | Cohort flow, inclusion/exclusion log, per-group and per-site counts, missing scan audit. |
| R02 | Align title, aims, methods and scope with the approved scientific question. Remove structural FreeSurfer analysis and Intrinsic Ignition from core scope. | Revision map and revised text; supporting structural preprocessing only where needed. |
| R03 | Voxel-wise ReHo using Kendall's W with 26 neighbors and center. | Tested implementation and individual NIfTI maps; group statistics with confound/multiplicity control. |
| R04 | Voxel-wise fALFF from non-band-pass-filtered BOLD, with verified TR and spectral convention. | Tested low-frequency/total-spectrum ratio, subject maps, group statistics. |
| R05 | Keep voxel-level analyses separate from ROI functional connectivity and parcel homogeneity; include group-specific baseline parcellation. | Feature definitions, FC matrices with Fisher Z where applicable, homogeneity, group maps and split-half stability. |
| R06 | Primary classifier SSAE + Softmax; pretrain then fine-tune; baseline logistic regression allowed. | Five-fold subject-disjoint evaluation with train/validation/test protocol and reproducible metrics. |
| R07 | Implement SHAP, Integrated Gradients, GradientSHAP, DeepLIFT; determine additional LIME requirement from proposal. | Attribution maps with correct feature-to-voxel geometry; methods, background/baseline and seeds recorded. |
| R08 | ROAR: remove important features, retrain from scratch and compare random removal. | Matched fractions, seeds, folds, curves and uncertainty. |
| R09 | Redefine boundaries using XAI and functional similarity with spatially coherent clustering. | Group-specific, documented NIfTI label maps, not just importance heatmaps or relabelled existing ROIs. |
| R10 | Compare new maps to Schaefer, AAL and Brodmann. | Common spatial support, fair atlas comparisons; Dice/matching, homogeneity, network coherence (delta eta squared as defined by cited method), silhouette and predictive utility. |
| R11 | Evaluate stability/reproducibility and sensitivity across CPAC, DPARSF and CCS where data permit; control site and other confounds. | Split-half, repeated seeds, cross-pipeline same-subject comparisons, sensitivity and limitations. |
| R12 | ADOS clinical association within eligible ASD participants. | Valid measure/module definition, missingness, covariate-adjusted estimates and multiplicity correction, or explicit unavailability. |
| R13 | Provide actual reproducible outputs and align Chapters 3/4. | Run manifest, numerical tables, figures, NIfTI maps, predictions and documented failures; proposal uses future tense for unexecuted work. |

## Source locations (for private source review)
Approved proposal: aims and novelty pp. 7–8; operational definitions pp. 9–10; methodology pp. 10–14; planned cohort and CV p. 12. Prior report: cohort pp. 5–7; functional preprocessing pp. 21–23; classification pp. 29–30. Verify these against the private originals before revising exact prose.

## Status
All R01–R13 are open. Repository initialization is not a scientific result.
