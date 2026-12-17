# Working instructions

- Start with PROJECT_STATUS.md, ROADMAP.md, docs/PROPOSAL_CHANGE_MATRIX.md and docs/REQUIREMENTS.md.
- Use only the files already supplied. The user has no further data or output files to provide; do not ask for unavailable files, download substitute data or infer missing results.
- Preserve the original approved proposal as the baseline. The recommended reduced scope is not approved until the supervisor explicitly accepts it.
- Do not rewrite the final proposal before the scope-approval gate.
- Distinguish verified archive outputs, report-only claims, metadata-only eligibility counts, code-only methods and planned/unexecuted methods.
- Never fabricate sample sizes, group splits, accuracy, p-values, effect sizes, maps or clinical associations.
- Never combine WSL Schaefer-200 and NYU Schaefer-400 cohorts.
- Work exclusively on main. Check the current parent SHA before commits; do not create branches or PRs unless the owner changes this rule.
- Keep the repository compact: source scripts, synthetic tests, aggregate audits and one clear document per purpose. Avoid duplicate reports and generated artifacts.
- Keep raw scans, participant-level phenotype/ADOS, subject-linked arrays, private documents, credentials, caches and individual anatomical previews out of this public repository.
- Preserve the distinction between voxelwise ReHo/fALFF and ROI/parcel metrics.
- If future model training is approved, split by subject before fitting transforms, feature selection, imputation, confound regression, harmonization, pretraining, tuning, XAI backgrounds or learned atlases. Keep outer test data untouched.
- Use reproducible scripts/configuration, deterministic seeds, versioned manifests and resumable processing.
- GitHub Actions is for lightweight compile, lint and integrity checks, not full fMRI processing.
- Update PROJECT_STATUS.md and docs/EVIDENCE.md after each completed gate. Keep comments and logs concise.
