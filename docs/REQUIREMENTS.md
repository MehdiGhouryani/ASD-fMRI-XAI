# Requirements and evidence disposition

The approved proposal and supervisor feedback are the baseline. This register distinguishes what was originally required from what the supplied evidence actually supports. Removing original core objectives requires supervisor approval.

| ID | Original requirement / issue | Evidence status | Proposed disposition |
|---|---|---|---|
| R01 | N=884 (408 ASD / 476 control), age 7–64 | Metadata gives 883 if age >=7; 884 only if one 6.47-year-old control is included. | Replace with pediatric cohort criteria; final processed N and split remain unknown. |
| R02 | Voxelwise BOLD functional maps | No voxelwise output maps in supplied ZIP. | Remove from reduced-scope candidate. |
| R03 | ReHo using KCC and 26 neighbours | No ReHo code/maps/results. | Remove; never substitute parcel homogeneity. |
| R04 | fALFF | No fALFF code/maps/results; report describes band-pass data. | Remove; full-spectrum denominator is not evidenced. |
| R05 | Functional connectivity | Six NYU ASD-only FC matrices verified; WSL Schaefer-200 FC described in report only. | Retain only as the core candidate method; disclose evidence status. |
| R06 | SSAE + Softmax | No implementation or metrics. | Remove only with supervisor approval. |
| R07 | SHAP, IG, GradientSHAP, DeepLIFT and LIME | No attribution outputs. | Remove only with supervisor approval. |
| R08 | ROAR | No feature-deletion/retraining or random-baseline outputs. | Remove only with supervisor approval. |
| R09 | XAI-guided new regions | Only fixed Schaefer atlases evidenced. | Remove new-boundary claim. |
| R10 | AAL/Brodmann comparison | No comparison outputs. | Remove. |
| R11 | Cross-pipeline consistency | WSL report describes CPAC; no verified DPARSF/CCS comparison outputs. | Remove cross-pipeline claim. |
| R12 | ADOS association | Fields exist; no matched 193 manifest or association output. Reliable child-candidate scores are ASD-only. | Exclude as primary objective. |
| R13 | Actual tables/maps/results | NYU integrity outputs exist; WSL A–F tables absent. | Do not claim missing numerical results. |
| R14 | Parcel homogeneity | Described for Schaefer-200 WSL run; no source table supplied. | Candidate retained metric, report-only. |
| R15 | Network FC / Yeo-7 | Described for WSL run; no source table supplied. | Candidate retained metric, report-only. |
| R16 | Motion/site confound control | OLS, FDR, within-site permutation and QC-FC described in report only. | Keep in candidate methods only with explicit report-only status. |
| R17 | FreeSurfer / Intrinsic Ignition | Structural/dynamic extras in practical report; not part of the core candidate method. | Exclude from proposal core. |

## Required consistency

- ReHo is voxelwise local Kendall concordance; parcel homogeneity is a parcel summary based on pairwise voxel-series correlation. They are not interchangeable.
- fALFF requires a defensible total-spectrum denominator; a band-pass-only derivative is insufficient.
- Schaefer-200 is fixed atlas parcellation, not an XAI-learned ASD-specific atlas.
- NYU Schaefer-400 is a separate run and must not be merged with WSL Schaefer-200.
- N=193 and its group split are report-only until a matching manifest is available.
- No classification metrics are available from the six-case NYU BOLD run.

See docs/PROPOSAL_CHANGE_MATRIX.md for the exact section-by-section changes.
