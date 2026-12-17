# Data contract

The dataset is stored outside GitHub in Google Drive. The Drive folder link is required before P1 begins; it has not yet been supplied in this project thread.

## Required inputs
- ABIDE-I phenotype and diagnostic labels.
- Preprocessed 4D resting-state BOLD derivatives, including an appropriate unfiltered derivative for fALFF.
- Motion/QC measures, TR, masks, spatial reference and preprocessing provenance.
- CPAC, DPARSF and CCS derivatives for sensitivity analysis where available.
- Schaefer, AAL and Brodmann reference atlases with version/source recorded.

## Storage
Keep raw scans, participant-level phenotype/ADOS, subject-linked time series, matrices, maps, model checkpoints and run caches in Drive. GitHub stores source code, schemas, tests, aggregate non-identifying reports and approved figures only. Do not commit the supplied ZIP as-is.

## Manifest
Maintain one private row per participant/scan/derivative: subject ID, site, group, age, sex, FD/QC, pipeline, band-pass/GSR flags, TR, path, shape/affine, checksum and exclusion reason. Clinical fields remain private.

## Data gates
- Reproduce inclusion/exclusion from source phenotype; report actual group/site counts.
- Confirm scans physically exist, are readable 4D functional images and match the subject and derivative.
- Verify non-band-pass input for fALFF and document TR, filtering and nuisance regression.
- Maintain common reference mask and voxel mapping.
- Stop if either group is absent or critical metadata are unresolved.
