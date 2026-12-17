# Protocol and decisions

**Authoritative scope:** the approved proposal plus the professor's 12 requirements. The previous suggestion to remove core methods is withdrawn.

| ID | Decision |
|---|---|
| D01 | Preserve ReHo, fALFF, SSAE+Softmax, four required XAI methods, ROAR, new regions, atlas comparisons, stability and conditional ADOS. |
| D02 | Keep the approved title; no title change is required by the 12-point list. |
| D03 | Do not invent final sample size or ASD/Control split. |
| D04 | Keep WSL N=193 separate from NYU data. |
| D05 | NYU ZIP verifies 6 ASD BOLD cases and 0 controls; it cannot support group inference. |
| D06 | WSL N=193 is report-only; exact manifest and group split unavailable. |
| D07 | ReHo/fALFF are voxelwise; FC and parcel homogeneity are ROI/parcel-level. |
| D08 | fALFF must use a signal retaining full-spectrum power in the denominator. |
| D09 | SSAE+Softmax is the primary model required by the professor; Logistic Regression is not a substitute. |
| D10 | All four named XAI methods are required; none can be replaced by LIME or another method. |
| D11 | ROAR must include retraining from scratch and random deletion baseline. |
| D12 | New atlas must be derived from voxelwise XAI maps and compared to Schaefer, AAL and Brodmann. |
| D13 | ADOS is conditional on valid matched scores and harmonized modules. |
| D14 | No result is reported as completed without code and saved outputs. |
| D15 | Public GitHub stores code and aggregate non-identifying audits only; no raw scans, participant-level phenotype/ADOS, subject-linked arrays or individual images. |

## Evidence labels
- **Verified:** directly inspected NYU ZIP and supplied phenotype files.
- **Report-only:** WSL multisite N=193 workflow and named A–F tables.
- **Metadata-only:** phenotype eligibility and ADOS counts.
- **Missing/unexecuted:** voxelwise maps, SSAE, XAI, ROAR, new atlas and validation outputs.

## Current execution limit
The available NYU ZIP contains ROI time series and FC matrices, not subject-level 4D BOLD NIfTI; it has no controls. The WSL manifest and result tables are absent. The Drive \`abide_t1.zip\` is 926.8 MB and could not be inspected through the available transfer limit; it is not verified as BOLD. Do not fabricate a complete run from these inputs.
