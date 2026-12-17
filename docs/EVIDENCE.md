# Evidence registry

## E01 — approved proposal
- Source: supplied 19-page \`کیمیاعلیجانی-پروپوزال.pdf\`.
- Scope: voxelwise ReHo/fALFF, SSAE+Softmax, XAI, ROAR, XAI-guided parcellation, atlas comparison, stability and conditional ADOS.
- Status: approved research scope; no proposal rewrite has been performed.

## E02 — practical report, WSL multisite pipeline
- Source: supplied 35-page \`گزارش.pdf\`.
- Describes N=193 children <=12, PCP quality_checked=True, Schaefer-200/Yeo-7, parcel homogeneity, FC/Fisher-Z, OLS/FDR, 5,000 within-site permutations and QC-FC.
- Missing: exact analyzed-subject manifest, ASD/Control split, WSL source code and A–F result tables.
- Status: report-only, not independently reproducible from supplied files.

## E03 — phenotype metadata
- Source: \`Pheno.csv\` and byte-identical \`Phenotypic_V1_0b_preprocessed1.csv\`.
- N=1,112 (539 ASD/573 Control).
- Age 7–64 + FILE_ID + FD<=0.2: 883 (408/475); no age floor: 884 (408/476).
- Pediatric age<=12 + FILE_ID + FD<=0.2: 234 (110/124); rater variants: 217, 233, 216.
- No PCP quality_checked column; metadata counts do not prove processed scans.
- ADOS reliable counts in pediatric candidate: ADOS_TOTAL 82 ASD/0 Control; Gotham total/severity 86 ASD/0 Control.

## E04 — NYU results ZIP
- Source: \`ABIDE_NYU_results.zip\`.
- SHA-256: \`8bfee8b771285d2ef160fd2cfa0d7328082693cec92c7e24f2f42557c0d1a025\`.
- 86 files; 135 phenotype records (61/74); 6 processed fMRI cases (6 ASD/0 Control).
- 6 ROI series (176x400), 6 raw Pearson FC matrices (400x400), one ASD mean FC matrix.
- No voxelwise ReHo/fALFF, SSAE, XAI, ROAR, new atlas, control FC, group statistics or classification metrics.
- The 193 reported in this ZIP is the count of T1 NIfTI files discovered, not processed BOLD subjects.

## E05 — supplied t1.py
- Static parse fails at empty except block (line 114); after minimal repair, a second syntax error appears at the unterminated warning f-string (line 371).
- References undefined \`report\` and \`report_text\`; no explicit results-directory initialization.
- Contains Schaefer-400 ROI extraction and Logistic Regression, not SSAE.
- No TR, temporal filter, confounds or sample mask are supplied in the saved extraction cache.
- ZIP says classification was skipped.

## E06 — Drive archive metadata
- File name: \`abide_t1.zip\`; size 926,821,217 bytes.
- Raw content download rejected by the available transfer limit; contents uninspected.
- Do not count it as usable BOLD or ReHo/fALFF input without verifying its contents.

## E07 — GitHub repository
- Main branch contains documentation, three aggregate audit scripts and synthetic tests.
- No executable scientific pipeline for the professor's missing analyses.
- CI tests code integrity only; it does not validate scientific outputs.

## Evidence labels
- Verified: direct file/array/metadata inspection.
- Report-only: described in the practical report but source outputs/manifest absent.
- Metadata-only: phenotype eligibility and clinical score counts.
- Missing/unexecuted: no output file or executed result supplied.
