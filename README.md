# ASD-fMRI-XAI

Evidence-first workspace for reviewing and revising the ASD resting-state fMRI proposal.

**Current state:** evidence audit and exact change matrix complete; supervisor scope approval pending. The final proposal has not been rewritten.

## Start here

1. Project status — PROJECT_STATUS.md
2. Exact proposal change matrix — docs/PROPOSAL_CHANGE_MATRIX.md
3. Readiness review — docs/PROPOSAL_READINESS_REVIEW.md
4. Requirements — docs/REQUIREMENTS.md
5. Protocol — docs/PROTOCOL.md
6. Evidence registry — docs/EVIDENCE.md
7. Implementation review — docs/IMPLEMENTATION_REVIEW.md
8. Roadmap — ROADMAP.md

## Evidence summary

- **WSL multisite report:** describes N=193 children, Schaefer-200/Yeo-7, parcel homogeneity and FC/statistical analyses. Its manifest, group split and A–F tables are unavailable; report-only.
- **NYU ZIP:** verifies 6 processed ASD BOLD cases and 0 controls. It is a technical FC pilot only.
- **Phenotype files:** support metadata counts, not proof of available/processed scans.

Do not merge the two runs or claim missing group comparisons, classifier metrics, voxelwise maps, XAI/ROAR results or a new atlas.

## Repository layout

| Path | Purpose |
|---|---|
| docs/ | Proposal review, change matrix, requirements, protocol and evidence registry |
| reports/audits/ | Human-readable and machine-readable aggregate audit reports |
| reports/public/ | Rules for any future public aggregate outputs |
| scripts/ | Standard-library audit utilities |
| tests/ | Synthetic unit tests; no participant data |
| data/README.md | Data availability and privacy rules |

## Engineering

- Python 3.11+; audit scripts use the Python standard library.
- Run checks: python -m compileall -q scripts tests
- Run tests: python -m unittest discover -s tests -v
- GitHub Actions runs lightweight compilation and unit tests, not fMRI processing.
- Work on main only; use small, coherent commits.
- Keep raw scans, participant-level phenotype/ADOS, subject-linked arrays, private documents, credentials and caches out of this public repository.
