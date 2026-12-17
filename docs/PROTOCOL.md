# Protocol decisions

Active direction: minimize new work, recover and validate the existing evidence, then revise the proposal. This decision log is not supervisor approval.

| Decision | Current position |
|---|---|
| D01 Cohort | No final processed sample selected. Prefer recovered original multisite Schaefer-200 analysis if its cohort and outputs are verifiable. NYU ZIP proves only 6 ASD and 0 controls. |
| D02 Study design | Comparative ASD/control only with valid evidence for both groups; otherwise propose descriptive ASD pilot or separately approved minimal rerun. |
| D03 Primary method | Atlas-based resting-state FC (Schaefer); distinguish 200-region multisite report from 400-region NYU output. Do not merge cohorts or resolutions. |
| D04 Preprocessing | Report describes CPAC, MNI152, band-pass and no-GSR; actual NYU derivative provenance, TR and motion handling still require verification. |
| D05 Statistics | NYU output is raw Pearson r, not demonstrated Fisher Z. Multisite OLS, homogeneity, permutation, QC-FC and sensitivity claims await independent tables and methods. |
| D06 Classification | Logistic Regression exists in source; NYU run report explicitly confirms it was skipped. No SSAE execution is verified. No performance claim. |
| D07 Original novelty | ReHo/fALFF, SSAE, XAI/ROAR, learned parcellation and atlas comparison are proposed for exclusion, conditional on supervisor approval. |
| D08 Clinical | ADOS metadata is not evidence of an association. No clinical/diagnostic utility claim from the current archive. |
| D09 Structural analysis | T1 QC is an existing supporting result, distinct from BOLD. FreeSurfer claims require independent evidence; avoid expanding core scope. |
| D10 Approval | Owner asked for proposal alignment and continuation. Final title, cohort, aims and removal of original novelty need supervisor approval and an evidence gate. |

## Evidence rule
Use verified artifacts, distinguish report-only statements and code-only methods, and report missing outputs. Do not invent sample sizes, accuracy, p-values, maps or conclusions. No new experiments until essential gaps are agreed.
