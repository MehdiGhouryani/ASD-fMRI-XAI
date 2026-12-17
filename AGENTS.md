# Working instructions

- Start with PROJECT_STATUS.md, ROADMAP.md and docs/REQUIREMENTS.md. Work on the active phase only.
- Preserve the original proposal as baseline. The active owner-directed goal is evidence-first proposal alignment, not completion of every original experimental method. Record discrepancies and proposed scope changes in docs/PROTOCOL.md; substantive changes require supervisor approval.
- Recover prior evidence before considering any rerun. Distinguish available metadata, report-only claims, code-only methods, and verified output. Do not start new experiments or finalize the proposal before the scope/evidence gate is met.
- Keep the repository current at every work session: update the existing status, requirements and evidence records; avoid redundant reports.
- Work exclusively on `main` for this project. Commit directly with a checked parent SHA; do not create development branches or pull requests unless the owner explicitly changes this rule.
- Keep `main` clean; use small, coherent commits, concise comments and diagnostic logs.
- Distinguish planned, implemented, tested, executed and validated. Never fabricate sample sizes, accuracy, p-values, maps or clinical associations.
- Split by subject before fitting transforms, feature selection, imputation, confound regression, harmonization, pretraining, tuning, XAI backgrounds or learned atlases. Fit on training data only; hold outer test sets untouched.
- Preserve voxel-to-feature mappings and spatial reference. Parcel-level measures cannot replace voxel-wise measures.
- Prefer reproducible scripts/configuration over hidden notebook state. Use deterministic seeds, versioned manifests and resumable processing.
- GitHub Actions are for lightweight tests, lint and integrity checks, not full fMRI processing.
- This is a public repository: publish code, tests, schemas and reviewed aggregate non-identifying outputs only. Never commit raw scans, participant-level phenotype/ADOS, subject-linked arrays, private documents, credentials or cache files.
- Update PROJECT_STATUS.md and docs/EVIDENCE.md at each completed gate. Avoid unrelated methods and duplicate outputs.
