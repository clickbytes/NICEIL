# I020 preregistration — 2026-12-07 UTC

## Candidate and rationale

Screen one alternative global mass-formula candidate: Zhao, Bao & Zhang, “Improved macroscopic microscopic mass formula,” Chinese Physics C 45 (2021) 074108, DOI 10.1088/1674-1137/abfaf2. The paper states that its training set contains 2,314 AME2016 atomic masses with Z,N>=8 and uncertainty <150 keV, and describes a separate 60-mass AME2016 evaluation subset with 150<uncertainty<400 keV. This is a candidate-source screen only; the reported 60 are not assumed independent or leakage-free without identities and formula/code audit.

## Predeclared screen

1. Inspect the full publisher article/supplement for equations, all parameters, domains, exact test-set identities, prediction tables, uncertainty and optimizer details. Record search scope and access/license terms.
2. Obtain AME2016 `mass16.txt` from an official AMDC/Argonne mirror, record byte size/hash and access terms; no redistribution. Independently parse fixed-width mass/uncertainty fields and evaluate the stated selection rule against the paper's training count 2,314. Reconstruct keys only locally; record their hash.
3. Determine whether full model predictions are explicitly released for all needed nuclei or can only be produced by implementing and minimizing the paper's shape-dependent formula. Do not execute that model/solver in this iteration. If no independent full table is found, the candidate is not yet a ready-to-score table.
4. Report aggregate AME2020/AME2026 post-training candidate-stencil counts outside fit membership using preregistered lattice-local Chebyshev radius-1 embargo. Require all measurement keys in S2n stencils to be absent from training; inspect no frozen I004 assignments or scores. This is a data feasibility count, not a model score.

## Stop rules

If access/version, exact fit selection, source data semantics, or public prediction availability is unresolved, stop as candidate-inconclusive. No solver, cost, parameter fit, calibration or holdout score. Any future model implementation needs its own preregistered numerical method/accuracy criteria before running.
