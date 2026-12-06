# I036 preregistration — roadmap gate and project-state reconciliation

Frozen 2026-12-06 UTC before editing project status files. Purpose: reconcile the current research manifest, thread/experiment registries and research README with the authoritative completed iteration reports, and adjudicate the fixed P2 gates using the unmodified roadmap criteria in `NICEIL_MASTER_RESEARCH.md` §14.

## Frozen criteria

- P0 implementation/validation status is taken from I012 and I024 within their documented source-integrity and protocol-review scopes.
- P1 implementation/validation status is taken from I002, I012, I023 and the source/version manifests; do not broaden the claim beyond documented record mapping, source samples and status metadata.
- P2 implementation gate is exactly the master-table output: a working SEMF solver with units and masks.
- P2 independent-validation gate is exactly the master-table criterion: reproduction in a second environment, a holdout benchmark, and reported errors. Credit only if the existing preregistered evidence I025/I026 and pinned output support all three. State explicitly that this does not establish prospective physical predictive validity or independent raw-measurement validation.
- Do not change any roadmap weights or infer partial percentages. Count a gate only if its full fixed criterion is supported by existing artifacts.

## Scope and prohibitions

Read current manifests, reports, source/version records, experiment code and already committed outputs only. Do not fetch data, run model calculations, open frozen R01/R02 key or outcome files, change splits, score a physical holdout, modify source code, or make a novelty claim. Correct stale metadata only; retain unresolved blockers and historical reports. Commit this preregistration before status edits.
