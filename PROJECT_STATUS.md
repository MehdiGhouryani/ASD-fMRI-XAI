# Project status

**Updated:** 2026-12-18  
**Current phase:** P2 complete — exact proposal change matrix prepared.  
**Final proposal:** not rewritten; supervisor scope decision pending.

## Phase status

| Phase | State |
|---|---|
| P0 — Audit supplied proposal, report, code, metadata and ZIP | Complete |
| P1 — Evidence and cohort reconciliation | Complete, with unresolved WSL manifest/group split |
| P2 — Exact proposal change matrix and recommended scope | Complete |
| P3 — Supervisor approval of reduced scope | Pending |
| P4 — Rewrite approved proposal | Blocked by P3 |
| P5 — Final supervisor-aligned consistency review | Pending |

## Core evidence

- WSL practical report describes a 193-child Schaefer-200/Yeo-7 multisite analysis, but the analyzed-subject manifest, ASD/control split and A–F result tables are absent. Treat these as report-only.
- Separate NYU ZIP verifies 6 processed BOLD cases (6 ASD, 0 controls), 6 time series (176×400) and 6 raw Pearson FC matrices (400×400). The ZIP says classification was skipped.
- Pheno.csv contains 1,112 phenotype records (539 ASD, 573 controls). Metadata filters do not reproduce the 193-person report cohort.
- Do not combine the WSL and NYU runs or claim group results from the NYU ZIP.
- The proposed reduced scope is Schaefer-200/Yeo-7 FC + parcel homogeneity. Removing ReHo/fALFF, SSAE, XAI, ROAR and new-atlas objectives requires supervisor approval.

## Documents

- Exact section-by-section changes: docs/PROPOSAL_CHANGE_MATRIX.md
- Full readiness/evidence review: docs/PROPOSAL_READINESS_REVIEW.md
- Revision map: docs/PROPOSAL_REVISION_MAP.md
- Requirements: docs/REQUIREMENTS.md
- Protocol decisions: docs/PROTOCOL.md
- Evidence registry: docs/EVIDENCE.md
- Implementation review: docs/IMPLEMENTATION_REVIEW.md

## Engineering

- Only main branch is used.
- Repository contains code, synthetic tests and aggregate non-identifying audit documents; no raw scans, subject-level arrays or private source data.
- Latest GitHub Actions run [50164017278](https://github.com/MehdiGhouryani/ASD-fMRI-XAI/actions/runs/50164017278): compile passed; 10 unit tests passed on the current main commit.
- CI checks Python compilation and unit tests only; it does not validate neuroimaging results.
