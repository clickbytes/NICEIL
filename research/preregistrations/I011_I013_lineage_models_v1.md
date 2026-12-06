# I011–I013 preregistration — 2026-12-06 UTC

Committed before source checks and model-selection results. No frozen holdout keys, endpoints, or scores may be inspected. No nuclear solver or holdout evaluation is authorized by this preregistration.

## Release / CI gate

Check local tag/release metadata, remote refs, and available CI tooling for `v0.3.0`. Record separately: local tag, remote tag, hosted release, and CI status. If the hosted status cannot be queried, report unknown; do not infer pass/fail from a local clean tree or branch tag.

## I011 / R01, H00/H01 — exact fit membership

Question: can exact FRDM2012 and HFB-24 training keys be reconstructed from original AME2003/AME2012 source records, model selection rules, and explicit author confirmation?

Predeclared sources to inspect: original AME2003 and AME2012 files/documentation, FRDM2012 and HFB-24 primary papers/supplements/author model notes, and written author confirmation if publicly available. Record URL, edition, access and reuse terms, source hash if obtained, mass convention, criteria, and exclusions. Do not equate absence from an older edition with proof of non-membership. Acceptance requires exact auditable key lists, a reproducible mapping to model inputs, and complete post-fit prediction stencils disjoint from training plus the declared neighbor embargo. If any element is missing, report negative feasibility and keep predictive scoring blocked. No holdout score.

## I012 / R14, H00 — independent I009 review

Question: can a second reviewer independently verify the full-file I009 aggregate, parser logic, and blinded official-table sample? The primary author may prepare materials but cannot self-certify this gate. A distinct named auditor and their independent procedure/results are required. If no independent auditor is available in this execution, record the gate open; do not increase validation progress or claim independent review.

## I013 / R02, H00/H02 — comparable M0/M1 and electronic correction

Question: can a published, comparable M0/M1 pair be identified, with same interaction/settings except for explicit known CSB/CIB additions, and a traceable electronic-binding correction source be frozen?

Predeclare the search across primary papers and supplements for microscopic/many-body mirror-energy calculations with both a charge-independent strong interaction plus physical Coulomb (M0) and the same setup with published CSB/CIB terms (M1). Record exact interaction, solver, basis/truncation, calibration domain, pair coverage, uncertainties, version/access terms, and whether predictions are published before relevant measurements. Separately locate a primary authoritative source for total electronic binding energies including stated uncertainties/convention. Acceptance requires matched M0/M1 predictions for eligible pairs without test tuning and an electron-correction source/precision budget. Otherwise report no comparable pair/source; do not score R02.

## Shared stopping rules

No solver, cost-incurring API, frozen-test inspection, model fitting, or holdout scoring. Stop on access terms that disallow the proposed use, missing source/version identity, or incomparable model settings. Q-0001 remains author-owned and unchanged. Progress remains 15% implementation / 10% independent validation unless a fixed weighted roadmap gate is documented as newly passed.
