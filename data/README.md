# Data and evidence intake

## Priority: recover small existing outputs first
The practical report describes a separate multisite Schaefer-200 analysis of 193 children. Obtain the actual files (not screenshots or report prose):
- A_parcel_homogeneity.csv
- B_network_fc.csv
- C_global_measures.csv
- D_edge_fc.csv
- E_network_permutation.csv
- F_qcfc.csv
- Original analyzed-cohort manifest with group/site, inclusion/QC status, and exact processed counts.
- Original multisite code/notebook, run configuration, output logs and any GSR/FD sensitivity tables (if available).

The names above come from the report; existence is not established. The manifest must match result rows and the exact atlas/derivative. Validate schemas, missingness, sample counts, effect sizes, raw/adjusted p-values and run provenance before accepting group findings.

## Already available
Full phenotype and NYU/youth metadata, supplied t1.py, and NYU result ZIP have been audited. They do not prove a 193-child processed cohort. The shared abide_t1.zip (~927 MB) was identified but contents were not inspected (reader limit 256 MiB). Its name suggests structural imaging; verify rather than infer contents.

## If essential rerun is approved
Provide accessible 4D BOLD derivatives and provenance, matching phenotype, motion/QC, TR, spatial reference and atlas version. T1 alone is insufficient. Prefer existing outputs and request raw images only when necessary.

## Storage
Keep participant-level records, raw scans, subject-linked arrays and private documents in authorized Drive storage. GitHub stores code, tests, aggregate non-identifying evidence and approved reports. Do not publish raw clinical data or private sharing links.

Use `python scripts/audit_phenotype.py /path/to/Pheno.csv` for aggregate metadata counts; this is not a physical-scan audit.
