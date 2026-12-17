# Working instructions

- Start with PROJECT_STATUS.md, ROADMAP.md and docs/REQUIREMENTS.md. Read only the files needed for the active phase.
- Preserve the approved proposal as the baseline. Record any proposed deviation in docs/PROTOCOL.md; substantive changes require supervisor approval. Do not silently change the research question, cohort, methods or success criteria.
- Work on the active phase only. Keep the main branch clean; use small, coherent commits, concise comments and diagnostic logs.
- Do not mark an analysis complete without a successful run, verified outputs, configuration, commit SHA, and evidence entry. Distinguish planned, implemented, tested, executed and validated.
- Never fabricate sample sizes, accuracy, p-values, maps or clinical associations. Missing inputs or failed checks must be reported.
- Split by subject before fitting any learned transform, feature selection, imputation, confound regression, harmonization, pretraining, tuning, XAI backgrounds or learned atlas used for predictive evaluation. Fit on training data only; hold outer test sets untouched until evaluation. Prevent duplicate participant/pipeline leakage.
- Preserve voxel-to-feature mappings and spatial reference; parcel-level measures cannot replace voxel-wise measures.
- Prefer reproducible scripts/configuration over notebooks with hidden state. Use deterministic seeds, versioned manifests and resumable processing.
- Test small synthetic/real pilot cases before full runs; GitHub Actions for lightweight tests only. Never publish clinical participant data or private thesis documents.
- Update PROJECT_STATUS.md and docs/EVIDENCE.md at each completed gate. No unrelated methods, decorative files or duplicate reports.
