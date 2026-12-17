# Data contract (external storage only)

Required sources: ABIDE-I phenotype, preprocessed 4D rs-fMRI derivatives (CPAC primary candidate; DPARSF/CCS for sensitivity), motion/QC, TR, standard-space masks and reference atlases (Schaefer, AAL, Brodmann). Verify source terms of use and permitted access.

Do not commit participant-level phenotype/ADOS, identifiable data, actual scans, personal documents or downloaded datasets. Use private approved storage with separate read-only inputs and generated outputs. No tokens or absolute personal paths in Git.

## Required external manifest
One row per participant/scan/derivative, with subject ID, site, diagnostic group, age, sex, FD/QC status, pipeline, band-pass/GSR flags, TR, file path, geometry/shape, file availability, checksum and exclusion reason. Clinical fields (FIQ/ADOS) remain private. Maintain a distinct cohort table and a file manifest; document repeated scans.

## Gates
- Reproduce eligibility from source phenotype; label ASD and control explicitly, without duplicate subjects.
- Report actual counts at each filter stage, by group/site; compare with proposal target, not assume equality.
- Verify scans physically exist, are readable 4D functional images, and correspond to the correct subject and derivative. T1 structural scans cannot substitute for BOLD.
- Verify non-band-pass derivative for fALFF; confirm TR, geometry and adequate valid timepoints.
- Maintain common reference mask, voxel index mapping and atlas versions.
- Block downstream execution if either group is absent or critical metadata are unresolved.

Publish only non-identifying aggregate cohort summaries and approved artifacts. A list of file paths alone is not evidence that images exist.
