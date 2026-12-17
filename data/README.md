# Data availability and privacy

All files currently available from the user's supplied project materials have been reviewed. The user has no additional source data or output files to provide. Do not repeatedly request the missing files.

## Separate runs

- **WSL multisite:** the practical report describes 193 children with AGE_AT_SCAN <=12 and a Schaefer-200/Yeo-7 analysis. The exact cohort manifest, ASD/control split, source code and A–F output tables are unavailable. These details remain report-only.
- **NYU pilot:** the supplied ZIP verifies 6 processed ASD BOLD cases and 0 controls, with six Schaefer-400 time series and six Pearson FC matrices. This is not a two-group cohort.

## Missing WSL artifacts

The report names demographics.csv, site_table.csv, A_network_fc.csv, B_parcel_homogeneity.csv, C_global_measures.csv, D_edge_fc.csv, E_network_permutation.csv and F_qcfc.csv. None is present in the supplied package. The 193-person analyzed-subject manifest is also absent.

## Metadata limits

The phenotype audit is in reports/audits/phenotype_cohort_audit.md and .json. The under-12 + FILE_ID + FD <=0.2 metadata filter gives 234 candidates (110 ASD, 124 controls); rater-QC variants give 217, 233 or 216. These counts do not prove image availability or processing and do not reproduce N=193. PCP quality_checked=True is not an explicit field in the supplied phenotype CSV.

## Privacy

This public repository stores source code, tests, aggregate non-identifying audits and documentation only. Never publish raw scans, participant-level phenotype/ADOS, subject-linked arrays, private documents, credentials, cache files or individual anatomical previews. Keep such materials in approved private storage.
