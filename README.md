# ASD-fMRI-XAI

Research workspace for revising the approved ASD resting-state fMRI proposal and producing reproducible experimental evidence.

**Current phase: P1 — evidence recovery and scope approval.**

## Objective
Align the existing proposal with verified prior ABIDE-I practical work, without rebuilding the entire thesis or inventing results. The candidate focus is atlas-based resting-state functional connectivity using Schaefer. A comparative ASD/control scope is conditional on recovering valid two-group evidence. The original XAI/voxelwise/deep-learning objectives remain documented as discrepancies requiring supervisor approval before removal or reinstatement. No new experiments are authorized by this scope update.

## Start here
- [AGENTS.md](AGENTS.md): research and implementation rules.
- [PROJECT_STATUS.md](PROJECT_STATUS.md): current status and blockers.
- [ROADMAP.md](ROADMAP.md): phases and acceptance gates.
- [Revision requirements](docs/REQUIREMENTS.md): traceable requests.
- [Proposal revision map](docs/PROPOSAL_REVISION_MAP.md): proposed chapter structure.
- [Protocol decisions](docs/PROTOCOL.md): confirmed constraints and open decisions.
- [Preliminary ZIP audit](reports/audits/preliminary_archive_audit.md): inspection of the supplied NYU results.
- [Phenotype cohort audit](reports/audits/phenotype_cohort_audit.md): reproducible aggregate cohort counts and the 884/883 discrepancy.
- [Implementation review](docs/IMPLEMENTATION_REVIEW.md): static review of the supplied t1.py and report.
- [Data contract](data/README.md): data and storage rules.

## Data policy
This repository is public. Keep source code, tests, configurations, aggregate non-identifying tables/figures and reproducibility records here. Keep raw scans, participant-level phenotype/ADOS, subject-linked arrays, private documents and credentials in approved Drive storage. Never publish raw archives or participant-level outputs. Reviewed group-level outputs may be placed in reports/public/.
