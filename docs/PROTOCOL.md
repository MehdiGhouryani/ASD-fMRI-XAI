# Protocol decisions

Active direction: revise the proposal to match supplied practical work, using only existing evidence. No new imaging analysis is authorized in this phase.

| Decision | Current position |
|---|---|
| D01 Primary cohort | Use the report-described WSL multi-site child cohort as the primary candidate (N=193 reported only). Group counts and manifest are unavailable. |
| D02 NYU run | Separate technical pilot only: 6 ASD, 0 controls; never merge with the WSL cohort. |
| D03 Primary methods | Schaefer-200/Yeo-7 cortical ROI time series, parcel homogeneity and FC as described in the report. Independent multi-site outputs are absent. |
| D04 Preprocessing | Report describes CPAC/PCP, MNI152, 0.01–0.1 Hz band-pass and GSR disabled. Source-level verification unavailable. |
| D05 Statistics | OLS, FDR, within-site 5,000 permutations, QC-FC and sensitivity are report-only. Do not cite numerical effects/p-values without tables. |
| D06 ReHo/fALFF | Not evidenced. Parcel homogeneity is not ReHo; band-pass data do not establish fALFF. |
| D07 Classifier | NYU Logistic Regression was skipped; no SSAE or valid classifier metrics. |
| D08 XAI/ROAR/atlas | No outputs. Remove from revised core scope only with supervisor approval. |
| D09 ADOS | Metadata exists, but no matched 193 cohort or association result. Not a primary objective. |
| D10 Structural/dynamic extras | T1/FreeSurfer is separate structural work; Intrinsic Ignition is described as next-step design. Exclude from core proposal. |
| D11 Approval | The reduced scope changes the original novelty. Supervisor approval is required before final text. |

## Evidence rule
Separate verified archive outputs, report-only methods/results and code-only methods. Never invent sample splits, p-values, accuracy, maps or clinical conclusions.