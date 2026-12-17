# Data contract

The dataset is stored outside GitHub in Google Drive. The shared `abide_t1.zip` (approximately 927 MB) was identified, but archive contents remain unverified due to the reader's 256 MiB per-file limit. Phenotype metadata and the previous NYU result archive have already been audited. An accessible extracted folder and the actual functional BOLD derivatives are still required to pass P1.

## Intake checklist
- Inspect the ZIP locally or in an authorized Drive-mounted runtime; list archive members without extracting if only an inventory is needed (`python -m zipfile -l /path/to/abide_t1.zip`). Keep file paths and subject-level records private.
- Distinguish structural T1 from 4D BOLD data; provide the functional derivative source, preprocessing strategy and metadata. T1 alone is insufficient for ReHo/fALFF.
- Preserve the original hierarchy, and keep both ASD and control groups traceable through the private manifest.
- Run `python scripts/audit_phenotype.py /path/to/Pheno.csv` for aggregate metadata counts. These counts do not verify scan availability.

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
