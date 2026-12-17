# ASD-fMRI-XAI

Evidence-first workspace for the approved ASD rs-fMRI/XAI thesis. The project follows the professor's 12 requirements without removing the approved research methods.

## Start here
1. [Professor requirements audit](docs/PROFESSOR_REQUIREMENTS_AUDIT.md)
2. [Proposal correction matrix](docs/PROPOSAL_CHANGE_MATRIX.md)
3. [Readiness review](docs/PROPOSAL_READINESS_REVIEW.md)
4. [Project status](PROJECT_STATUS.md)
5. [Roadmap](ROADMAP.md)
6. [Evidence registry](docs/EVIDENCE.md)
7. [Implementation review](docs/IMPLEMENTATION_REVIEW.md)

## Scope retained
Voxelwise ReHo/KCC and fALFF; ROI functional connectivity; SSAE+Softmax; SHAP, Integrated Gradients, GradientSHAP and DeepLIFT; ROAR; XAI-guided clustering/new atlas; Schaefer/AAL/Brodmann comparison; homogeneity, stability and reproducibility; ADOS association when valid data exist.

## Evidence at a glance
- WSL report describes N=193 children, but the exact processed-subject manifest and ASD/Control split are missing.
- Separate NYU ZIP verifies only 6 processed ASD BOLD cases and 0 controls; it is a technical ROI/FC pilot.
- The NYU ZIP has no voxelwise ReHo/fALFF, SSAE, XAI, ROAR or new-atlas outputs.
- The current repo contains audit utilities/tests, not the full scientific pipeline.

## Layout
- \`docs/\`: professor audit, proposal change matrix, requirements, protocol and evidence.
- \`reports/audits/\`: aggregate non-identifying audits.
- \`scripts/\`: audit utilities.
- \`tests/\`: synthetic tests.
- \`data/README.md\`: data availability and privacy.

## Engineering
- Python 3.11+.
- \`python -m compileall -q scripts tests\`
- \`python -m unittest discover -s tests -v\`
- GitHub Actions validates lightweight code/tests, not neuroimaging results.
- Use main only. Keep raw scans, participant-level phenotype/ADOS, subject-linked arrays and individual images out of this public repository.
