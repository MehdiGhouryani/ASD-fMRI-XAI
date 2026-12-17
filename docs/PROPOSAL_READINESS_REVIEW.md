# Proposal readiness review — professor's 12 requirements

**Decision:** retain the approved proposal and address only the professor's 12 points. The previous reduced-scope recommendation is withdrawn. No proposal text has been rewritten.

## Evidence reviewed
Approved proposal (19 pages), practical report (35 pages), supplied \`t1.py\`, phenotype CSVs, NYU inventory and \`ABIDE_NYU_results.zip\`. The Drive metadata identifies \`abide_t1.zip\` at 926,821,217 bytes; its raw content exceeded the available 256 MiB transfer limit and was not inspected.

## Main finding
The professor's feedback is correct: the practical work shown in the supplied files does not demonstrate completion of the proposal's central voxelwise, SSAE, XAI, ROAR and new-atlas components. The report describes a separate WSL multisite run, but its cohort manifest and result tables are missing. The NYU ZIP is only a six-subject ASD-only ROI/FC pilot.

## Cohort facts
- \`Pheno.csv\`: 1,112 phenotype records (539 ASD, 573 Control).
- Strict age 7–64 + FILE_ID + FD <=0.2: 883 (408/475).
- Omitting minimum age gives 884 (408/476), including one 6.47-year-old control.
- Age <=12 + FILE_ID + FD <=0.2: 234 (110/124); rater variants: 217, 233 and 216.
- WSL report: N=193 children, but exact manifest and ASD/Control split are absent. The phenotype CSV does not contain PCP \`quality_checked=True\`.
- NYU phenotype: 135 (61/74); actual processed fMRI: 6 ASD, 0 controls.
- The NYU ZIP also reports 193 T1 files discovered; this is a T1 file count, not the WSL 193-child BOLD cohort.

## Verified NYU ZIP contents
- 86 files, 57,068,765 uncompressed bytes.
- 6 ROI time series, each 176×400; 6 raw Pearson FC matrices, each 400×400.
- One ASD mean FC matrix.
- No control FC, group difference, ReHo, fALFF, SSAE, XAI, ROAR, new atlas or classifier metrics.
- \`overall_report.txt\` explicitly says classification was skipped due to no processed controls.
- Cache metadata shows no TR, temporal filter, confounds or sample mask supplied to the ROI extraction call.
- T1 QC images are structural QC, not BOLD QC.

## Code/repository facts
- Supplied \`t1.py\` is syntactically invalid: an empty \`except\` block at line 114 and an unterminated warning f-string at line 371.
- It also references undefined \`report\`/\`report_text\`, does not initialize the results directory, and contains Logistic Regression rather than SSAE.
- The script's classifier was skipped in the actual ZIP.
- GitHub repository currently contains audit scripts, tests and documentation only; no executable scientific pipeline for the professor's missing analyses.

## ADOS
- In the age<=12 metadata candidate, 82 reliable ADOS_TOTAL and 86 reliable ADOS-Gotham scores are present; all are ASD.
- The six processed NYU ASD cases have reliable Module-3 scores, but n=6 is too small for a robust inferential association.
- No valid ADOS association for the report's 193-person WSL cohort can be confirmed without its manifest.

## What this means
1. The proposal can be corrected now to specify all 12 professor requirements precisely.
2. The exact final cohort counts cannot be written as facts until the processed-subject manifest is known.
3. The supplied ZIP cannot support two-group comparisons or voxelwise maps.
4. The report-described WSL analyses remain report-only until their code, manifest and A–F output tables are available.
5. The present package is insufficient to generate the missing ReHo/fALFF/SSAE/XAI/ROAR/new-atlas results. Do not fabricate them.

See \`docs/PROFESSOR_REQUIREMENTS_AUDIT.md\` and \`docs/PROPOSAL_CHANGE_MATRIX.md\` for the detailed point-by-point plan.
