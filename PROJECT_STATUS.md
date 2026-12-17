# Project status

**Updated:** 2026-12-18  
**Current phase:** deep audit of professor's 12 requirements complete.  
**Approved research scope:** preserved. No proposal text rewritten yet.

## Decisions
- The previous reduced-scope recommendation is withdrawn.
- No core method is removed: ReHo, fALFF, SSAE+Softmax, SHAP, Integrated Gradients, GradientSHAP, DeepLIFT, ROAR, XAI-guided clustering, Schaefer/AAL/Brodmann comparison, stability and conditional ADOS remain.
- Approved title remains unchanged.
- Only professor-requested corrections are in scope.

## Verified evidence
- Pheno.csv: 1,112 records (539 ASD, 573 controls).
- Age 7–64 + FILE_ID + FD<=0.2 gives 883 (408/475); 884 (408/476) includes one 6.47-year-old control.
- Pediatric metadata candidate: 234 (110/124); rater-QC variants 217, 233 and 216.
- WSL practical report says N=193 but the exact manifest and group split are unavailable.
- Separate NYU ZIP: 135 phenotype rows (61/74), 6 processed BOLD (6 ASD/0 controls), 6 ROI time series (176x400), 6 Pearson FC matrices (400x400); no classification.
- Six NYU processed ASD cases have reliable ADOS Module 3 scores, but n=6 is not a robust inferential sample.
- The Drive file \`abide_t1.zip\` is 926.8 MB; raw contents could not be inspected. It is not verified as 4D BOLD.

## Blockers
- No verified 193-person WSL subject manifest or ASD/Control split.
- No WSL A–F result tables or runnable WSL analysis code.
- No subject-level 4D BOLD NIfTI in the NYU ZIP.
- No ReHo/fALFF, SSAE, XAI, ROAR, new-atlas or atlas-validation outputs.
- Supplied t1.py is syntactically invalid and contains Logistic Regression, not SSAE.
- GitHub repository currently contains audit utilities and tests, not the scientific pipeline.

## Documents
- Detailed 12-point audit: docs/PROFESSOR_REQUIREMENTS_AUDIT.md
- Exact proposal change matrix: docs/PROPOSAL_CHANGE_MATRIX.md
- Requirements: docs/REQUIREMENTS.md
- Evidence: docs/EVIDENCE.md
- Implementation review: docs/IMPLEMENTATION_REVIEW.md
- Roadmap: ROADMAP.md

## Engineering
- Work on main only.
- Public repository contains documentation, audit code and synthetic tests; do not publish participant-level health/neuroimaging data.
- Last verified CI before this update: [50164173935](https://github.com/MehdiGhouryani/ASD-fMRI-XAI/actions/runs/50164173935), 10 tests passed.
