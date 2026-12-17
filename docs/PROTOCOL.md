# Protocol and scope decisions

**Current state:** evidence review complete. The recommended reduced scope is not yet approved by the supervisor. No new imaging run, data download or proposal rewrite is authorized in this phase.

| ID | Topic | Current decision/state |
|---|---|---|
| D01 | Available data | Use only the files already supplied. The user has no further source data or outputs to provide. |
| D02 | WSL multisite cohort | 193 children with AGE_AT_SCAN <=12 is report-reported. Exact manifest and ASD/control split are unavailable; not independently verified. |
| D03 | NYU run | Separate technical pilot: 6 processed ASD BOLD cases, 0 controls. Never merge with WSL. |
| D04 | Candidate retained method | Schaefer-200/Yeo-7 cortical ROI time series, parcel homogeneity, FC/Fisher-Z, network summaries and report-described multisite statistics. Report-only until source tables are independently checked. |
| D05 | Preprocessing | Report describes CPAC/PCP, MNI152, 0.01–0.1 Hz band-pass and GSR disabled. Do not claim DPARSF/CCS comparison without evidence. |
| D06 | ReHo/fALFF | No outputs. Parcel homogeneity is not ReHo; band-pass data do not establish the full-spectrum fALFF denominator. |
| D07 | Classifier | Original proposal specifies SSAE + Softmax. NYU Logistic Regression was coded but skipped. No valid classifier metrics exist in supplied outputs. |
| D08 | XAI/ROAR | No attribution maps, ROAR retraining or random-baseline outputs. |
| D09 | Atlas | Schaefer-200/400 are fixed atlases. No XAI-guided new boundaries or AAL/Brodmann comparison exists. |
| D10 | ADOS | Metadata exists but no matched 193-person manifest or association analysis. Reliable scores in the simple child candidate are ASD-only; not a primary objective. |
| D11 | Structural/dynamic extras | FreeSurfer/T1 and Intrinsic Ignition are outside the core candidate proposal. |
| D12 | Proposed scope reduction | FC + parcel homogeneity is recommended only if the supervisor explicitly approves the changed novelty and removed objectives. |
| D13 | Sample wording | Do not state N=193 as independently verified or invent group counts. Use “reported N=193; group split unavailable” until validated. |
| D14 | Scientific claims | No p-values, effect sizes, accuracy, diagnostic performance, maps or clinical associations without actual outputs. |

## Evidence labels

- **Verified output:** directly inspected files/arrays in the supplied NYU ZIP.
- **Report-only:** described in the practical report but source code, manifest or result tables are absent.
- **Metadata-only:** phenotype eligibility counts; does not prove scan availability or processing.
- **Planned/unexecuted:** present in proposal or code design but no executed result is supplied.

## Stop conditions

- Do not ask the user to upload files they have already said are unavailable.
- Do not download substitute data or launch new imaging analyses under the current constraint.
- Do not combine WSL N=193 and NYU N=6.
- Do not rewrite the final proposal until the reduced scope is approved.
