# ASD-fMRI-XAI

Research workspace for revising a resting-state fMRI research proposal and aligning its implementation with the revision requirements.

**Current phase: P0 — Foundation initialized; scientific protocol and data audit pending.**

## Objective
Compare ASD and typically developing controls using ABIDE-I BOLD signals, voxel-wise ReHo/fALFF, functional connectivity, SSAE + Softmax, XAI/ROAR, and data-driven functional parcellation. Deliver a coherent revised proposal and methodology, followed by reproducible experimental evidence for Chapters 3–4.

## Start here
- [AGENTS.md](AGENTS.md): implementation and research rules.
- [PROJECT_STATUS.md](PROJECT_STATUS.md): current state and next action.
- [ROADMAP.md](ROADMAP.md): phases and acceptance gates.
- [Revision requirements](docs/REQUIREMENTS.md): traceable scientific requirements.
- [Protocol decisions](docs/PROTOCOL.md): confirmed constraints and unresolved choices.
- [Data contract](data/README.md): required datasets and checks.
- [Evidence registry](docs/EVIDENCE.md): result and revision traceability.

No experimental findings have been validated by this repository yet. The initial scope is proposal/protocol preparation; computational execution is gated by data and protocol verification.

## Data policy
Keep participant-level records, private documents, NIfTI images, credentials, and large generated outputs outside Git. Only publish approved, non-identifying aggregate summaries and reproducibility metadata. See data/README.md.
