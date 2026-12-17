# ABIDE phenotype cohort audit

**Scope:** aggregate audit of the supplied Pheno.csv, phenotypic_youth.csv, phenotypic_NYU.csv, and NYU fMRI inventory. No participant-level rows or identifiers are published.

## Main phenotype file

Pheno.csv contains 1,112 records: 539 ASD and 573 controls. Ages range from 6.47 to 64 years; 20 distinct SITE_ID labels are present.

| Selection rule | N | ASD | Control |
|---|---:|---:|---:|
| All phenotype records | 1,112 | 539 | 573 |
| Age 7–64 inclusive | 1,111 | 539 | 572 |
| FILE_ID present (not no_filename) | 1,035 | 505 | 530 |
| func_mean_fd <= 0.2 mm | 937 | 424 | 513 |
| Age 7–64 + FILE_ID present + FD <= 0.2 | 883 | 408 | 475 |
| FILE_ID present + FD <= 0.2, without age floor | 884 | 408 | 476 |
| Age <= 12 + FILE_ID present + FD <= 0.2 | 234 | 110 | 124 |

## Critical sample-size discrepancy

The proposal specifies 884 participants (408 ASD, 476 controls) and an age range of 7–64 years. The supplied phenotype file reproduces the exact 884 / 408 / 476 counts only when the age lower bound is not applied. The additional record is a control aged 6.47 years with a filename field and mean FD <= 0.2 mm.

Applying the stated age range of 7–64 produces 883 participants (408 ASD, 475 controls). Therefore, the proposal's stated age criterion and stated final sample count do not currently agree. This must be resolved explicitly; do not silently change the age criterion or the count.

**Important:** FILE_ID being present is only a phenotype metadata check. It does not prove that the corresponding scan is present, readable, correctly matched, or from the intended preprocessing derivative. Actual NIfTI availability and QC must be verified before the final cohort is declared.

## Other cohort files

| File | Records | ASD | Control | Age range | Sites |
|---|---:|---:|---:|---:|---:|
| Pheno.csv | 1,112 | 539 | 573 | 6.47–64 | 20 |
| phenotypic_youth.csv | 770 | 380 | 390 | 6.47–18.00 | 18 |
| phenotypic_NYU.csv | 135 | 61 | 74 | 6.47–17.88 | 1 |

The NYU file is a single-site subset and cannot stand in for the full multi-site ABIDE-I cohort. The NYU fMRI inventory contains 125 paths. The previous ZIP audit found only six processed fMRI scans, all ASD, and no processed controls.

The report's separate 193-person child cohort is not reproduced by the simple age <= 12, filename-present and FD <= 0.2 filters on Pheno.csv (these yield 234). The report also refers to PCP quality_checked=True; the exact query/download manifest or a participant-level inclusion manifest is needed to reproduce 193.

## ADOS availability

The phenotype file contains candidate clinical fields, but score variants are not interchangeable. After excluding missing and sentinel values, numeric entries include:
- ADOS_TOTAL: 383 ASD and 32 controls.
- ADOS_GOTHAM_TOTAL: 257 ASD and 16 controls.

These counts do not establish that the scores are directly comparable. Before an ADOS association analysis, inspect module, instrument/version, scoring rules, age suitability, missingness and the reason scores appear in control records. Analyze compatible modules/scales separately or use a justified harmonization plan.

## QC metadata

The file includes func_mean_fd and PCP functional-QC fields:
- qc_func_rater_2: 842 OK, 207 maybe, 51 fail, 12 missing.
- qc_func_rater_3: 1,035 OK, 76 fail, 1 missing.

These fields need an explicit pre-registered combination rule. A strict OK decision from one rater is not equivalent to the proposal's quality_checked=True setting, and phenotype metadata is not a substitute for BOLD image QC.

## Decision required before the main run

1. Confirm whether the final study is full multi-site ABIDE-I (as in the proposal) or a restricted child cohort.
2. Resolve the 6.47-year-old control and the 884-versus-883 discrepancy.
3. Define how FILE_ID, physical scan availability, func_mean_fd, PCP QC ratings and derivative provenance jointly determine inclusion.
4. Rebuild the cohort from the actual functional NIfTI files and publish only aggregate flow counts.
