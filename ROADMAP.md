# Roadmap

Each phase has a gate. Work in order; use a small two-group pilot before expensive runs. Proposal revision is developed alongside technical evidence, but a proposal may describe planned work, never imply it was executed.

| Phase | Work | Acceptance gate |
|---|---|---|
| P0 | Reconcile source proposal, review requests, prior methods and outputs. Draft revised protocol and resolve ambiguities. | Requirements traceable; proposed changes marked; source inventory; approval-dependent decisions clearly identified. |
| P1 | Obtain ABIDE-I phenotype and functional derivatives, validate identifiers, labels, QC, age, FD, TR, masks, affine and scan availability. | Reproducible cohort flow, ASD/control counts, missing/excluded reasons, data provenance, pilot with both groups. |
| P2 | Compute unsmoothed voxel-wise KCC ReHo (center + 26 neighbors) and fALFF on unfiltered data; ROI FC, homogeneity and baseline group parcellation. | Tested numerical definitions, subject maps, aligned features, group effect/statistical maps and corrected inference; pilot then complete cohort. |
| P3 | Train SSAE with unsupervised pretraining, sparsity and supervised Softmax fine-tuning; logistic regression baseline. | Fixed 5 outer folds, internal validation, leakage tests, out-of-fold predictions, accuracy/balanced accuracy/sensitivity/specificity/precision/F1/AUC and uncertainty. |
| P4 | SHAP, Integrated Gradients, GradientSHAP, DeepLIFT; assess LIME requirement. ROAR with random removal baseline. | Fold-safe attributions, voxel mapping, multiple removal fractions/seeds, from-scratch retraining, comparable curves and method selection. |
| P5 | Group-specific baseline maps and XAI-guided spatial parcellation using BOLD connectivity, validate against Schaefer/AAL/Brodmann. | NIfTI label maps, fair common-mask comparison, homogeneity, network coherence, Dice, silhouette, split-half stability, cross-pipeline repeatability and held-out diagnostic evaluation; ADOS analysis if eligible. |
| P6 | Finalize revised proposal and reconcile Chapters 3–4 with actual evidence. | All required items mapped to text and evidence; final tables/figures/maps, run metadata and limitations; no unsupported claims. |

## Execution rules
- P0 can proceed without scans; P1 is the data gate.
- Use externally stored data and configurable input/output roots.
- Reuse proven prior code only after checking correctness against the new protocol.
- Record negative or inconclusive results rather than optimize for desired outcomes.
