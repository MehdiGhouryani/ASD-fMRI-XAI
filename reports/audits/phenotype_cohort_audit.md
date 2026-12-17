# ABIDE phenotype cohort audit

**Scope:** aggregate audit of supplied phenotype files. No participant-level rows or identifiers are published.

## Main phenotype file

Pheno.csv contains 1,112 records: 539 ASD and 573 controls. Ages range from 6.47 to 64 years; 20 SITE_ID labels are present. Pheno.csv and Phenotypic_V1_0b_preprocessed1.csv are byte-identical.

| Selection rule | N | ASD | Control |
|---|---:|---:|---:|
| All phenotype records | 1,112 | 539 | 573 |
| Age 7–64 inclusive | 1,111 | 539 | 572 |
| FILE_ID present | 1,035 | 505 | 530 |
| func_mean_fd <=0.2 mm | 937 | 424 | 513 |
| Age 7–64 + FILE_ID + FD <=0.2 | 883 | 408 | 475 |
| FILE_ID + FD <=0.2, no age floor | 884 | 408 | 476 |
| Age <=12 + FILE_ID + FD <=0.2 | 234 | 110 | 124 |
| Child candidate + rater 2 = OK | 217 | 102 | 115 |
| Child candidate + rater 3 = OK | 233 | 110 | 123 |
| Child candidate + both raters = OK | 216 | 102 | 114 |

## Critical sample-size discrepancies

The proposal specifies 884 participants (408 ASD, 476 controls) and age 7–64. The exact 884/408/476 count is reproduced only when the minimum age is not applied; the extra record is a control aged 6.47. Enforcing age 7–64 gives 883/408/475.

The practical report describes a separate 193-child cohort selected using age <=12, FILE_ID, mean FD <=0.2 and PCP quality_checked=True. The supplied CSV has no explicit quality_checked column. The first three filters produce 234, while available rater-OK variants produce 217, 233 or 216. Thus N=193 and its ASD/control split cannot be reproduced from the supplied phenotype metadata. The 234-person count is a metadata candidate only, not the processed cohort.

## Other cohort files

| File | Records | ASD | Control | Age range | Sites |
|---|---:|---:|---:|---:|---:|
| Pheno.csv | 1,112 | 539 | 573 | 6.47–64 | 20 |
| phenotypic_youth.csv | 770 | 380 | 390 | 6.47–18.00 | 18 |
| phenotypic_NYU.csv | 135 | 61 | 74 | 6.47–17.88 | 1 |

The NYU file is a single-site phenotype subset, not the multi-site 193-child processed cohort. Its ZIP contains only six processed BOLD cases (6 ASD, 0 controls).

## ADOS availability

Within the 234-person metadata child candidate, after excluding sentinel values and requiring ADOS_RSRCH_RELIABLE=1, valid entries are:
- ADOS_TOTAL: 82 ASD, 0 controls.
- ADOS_GOTHAM_TOTAL/severity: 86 ASD, 0 controls.

These are not counts from the unknown 193-person manifest and do not establish an ADOS association. No ADOS analysis is present in the supplied outputs.

## QC metadata

Full-file counts: qc_func_rater_2 = 842 OK, 207 maybe, 51 fail, 12 missing; qc_func_rater_3 = 1,035 OK, 76 fail, 1 missing. Rater flags are not interchangeable with PCP quality_checked=True.

## Decision

Use N=193 only as a number stated in the practical report, not as an independently verified cohort count. The group split, exact inclusion list and sample flow are unavailable. Do not replace these with the 234 metadata candidates or the NYU 6/0 BOLD pilot.
