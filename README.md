# ASD-fMRI-XAI

Research workspace for revising the approved ASD resting-state fMRI proposal and producing reproducible experimental evidence.

**Current phase: P0 — source reconciliation and archive audit.**

## Objective
Compare ASD and typically developing controls using ABIDE-I BOLD data, voxel-wise ReHo/fALFF, functional connectivity, SSAE + Softmax, XAI/ROAR, and XAI-guided functional parcellation. Deliver a coherent revised proposal and methodology, then evidence-backed outputs for Chapters 3–4.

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
