# Revision requirements — original commitments and evidence-based disposition

The original proposal and supervisor review remain the baseline. The owner's direction is to align the proposal with existing practical work and real evidence, not to invent missing results. Removing original core commitments requires supervisor approval.

| ID | Original requirement / issue | Evidence-based disposition |
|---|---|---|
| R01 | Sample size 884 (408/476), age 7–64 | Metadata gives 883 if age>=7, or 884 if one 6.47-year-old control is included. Report describes a separate 193-child cohort; group split unavailable. |
| R02 | Title, aims and scope | Candidate reduced scope: multisite Schaefer-200/Yeo-7 cortical FC and parcel homogeneity. Approval required. |
| R03 | Voxelwise ReHo/KCC | No maps or code/output; not interchangeable with parcel homogeneity. Proposed removal. |
| R04 | Voxelwise fALFF | No maps or code/output. Report describes band-pass data; fALFF needs a valid total-spectrum denominator. Proposed removal. |
| R05 | ROI FC and parcel homogeneity | Six NYU ASD-only FC matrices verified; multi-site Schaefer-200 FC/homogeneity described in report only. |
| R06 | SSAE + Softmax | No implementation or metrics. NYU Logistic Regression coded but explicitly skipped. Proposed removal. |
| R07 | SHAP, IG, GradientSHAP, DeepLIFT/LIME | No attribution outputs. Proposed removal. |
| R08 | ROAR | No retraining or random-baseline outputs. Proposed removal. |
| R09 | XAI-guided new regions | Only fixed Schaefer atlases evidenced. Proposed removal. |
| R10 | Schaefer/AAL/Brodmann comparison | No comparison outputs. Proposed removal. |
| R11 | Cross-pipeline reproducibility and confound handling | WSL OLS/QC-FC/permutation and sensitivity are report-only; CPAC pipeline described. No verified cross-pipeline result. |
| R12 | ADOS association | Fields exist, but no matched 193 manifest or association output. Exclude from primary aims. |
| R13 | Real tables/maps/results | NYU integrity outputs exist; multi-site tables absent. Report only verified artifacts. |

## Sources
Proposal: title p. 1; problem pp. 3–4; novelty/objectives pp. 7–8; questions/hypotheses pp. 8–9; definitions pp. 9–10; methods/sample pp. 10–14. Practical report: child cohort pp. 5–7; multi-site FC methods pp. 21–27; statistical methods pp. 26–29; NYU classification pp. 28–30; Intrinsic Ignition as next step pp. 30–32.