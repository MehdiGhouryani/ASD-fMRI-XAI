# Data and evidence

All user-supplied project files currently available have been reviewed. The user has no additional local WSL outputs or source files to provide; the current proposal decision must use this evidence package only.

## Primary and secondary runs
- Primary candidate: WSL multi-site Schaefer-200/Yeo-7 child analysis, N=193 as stated in the practical report. The cohort manifest, ASD/control split and A–F tables are absent.
- Separate technical pilot: NYU Schaefer-400 ZIP, 6 ASD and 0 controls. Do not merge the runs.

## Missing multi-site artifacts
The practical report names demographics.csv, site_table.csv, A_network_fc.csv, B_parcel_homogeneity.csv, C_global_measures.csv, D_edge_fc.csv, E_network_permutation.csv and F_qcfc.csv. None is present in the supplied ZIP or other supplied files. The exact 193-person manifest is also absent. The user has confirmed no further source files are available; do not repeatedly request them.

## Cohort audit
See reports/audits/phenotype_cohort_audit.md. The 193-person count cannot be reproduced from supplied phenotype metadata. The simple under-12 + FILE_ID + FD<=0.2 filter gives 234 (110 ASD, 124 controls); QC-rater variants do not yield 193. PCP quality_checked=True is not an explicit field in the supplied CSV.

## Existing NYU output
See reports/audits/preliminary_archive_audit.md. The ZIP contains six ASD-only BOLD cases and no control BOLD results. It supports a technical FC pilot only.

## Storage
The public GitHub repository stores code, tests, aggregate non-identifying audits and proposal documentation. Do not publish raw scans, participant-level phenotype/ADOS, subject-linked arrays, private documents or credentials.
