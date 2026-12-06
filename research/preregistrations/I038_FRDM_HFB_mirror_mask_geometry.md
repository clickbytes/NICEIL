# I038 preregistration — FRDM/HFB mirror-overlap of separation masks

Frozen 2026-12-06 UTC before reading the I006 pointwise atlas values. Research threads R01/R02/R14; hypotheses H00/H01/H02. This is a descriptive reanalysis of archived published model outputs, not a held-out prediction test.

## Inputs and provenance

Use only the already audited local I006 common-domain atlas `research/outputs/i006/pointwise_atlas.csv` (expected SHA-256 `1c04c5bf68faaa51d25a164a362e786cbcd931da35964f66d78cdb51847ec344`) generated from FRDM2012 `external/reference_data/model_audits/i003/frdm2012.json` (SHA-256 `35e8582edb40e04af16e31c5f71bb7167b0f74ed45fb8d041ec0faf81d0fc8e9`) and HFB-24 `external/reference_data/model_audits/i003/hfb24-dat` (SHA-256 `23ced4dcf37a9ba7a06130c5f71bb7167b0f74ed45fb8d041ec0faf81d0fc8e9`). Verify these hashes before reading values. Source terms do not establish redistribution permission; keep all new pointwise results local/ignored and commit only aggregate counts, method and hashes. Do not fetch new external files.

## Frozen analysis

Work only in raw integer `(Z,N)` coordinates; do not select or optimize a plotting transform. For each model separately, define:

- primary `M2`: both `S2n>0` and `S2p>0`;
- sensitivity `M1`: both `S1n>0` and `S1p>0`;
- sensitivity `M_all`: all four `S1n,S1p,S2n,S2p>0`.

A value is usable only when its required stencil is complete in the I006 atlas. Missing is never zero. For each mask define the symmetric mirror-support set `D*` as common-domain keys `(Z,N)` for which `(N,Z)` also exists and all required observables are complete at both keys. Before any overlap metric, report total domain size, support size, missing/support exclusions, and source-table-edge-distance distribution for `D*`; report a sensitivity restricted to keys and reflected keys at least two cells from the relevant model-table edge only if the existing atlas contains the declared edge-distance fields.

On `D*`, calculate positive-set exchange Jaccard `J=|M ∩ swap(M)|/|M ∪ swap(M)|`, where `swap(M)={(N,Z):(Z,N)∈M}`, and `eta=1−J`; report integer numerator and denominator. Calculate the same metrics separately for FRDM2012 and HFB-24 and each of the three masks. If the denominator is zero, report NA. No p-values, confidence intervals, or inference against truth: the archived model tables have no comparable pointwise uncertainty. Do not infer a Coulomb effect from cross-model differences; neither table supplies the required matched Coulomb/CSB ablation.

## Stop rules and prohibited access

If any expected hash fails or the required fields are missing, stop and report failure without substituting a source or inferring values. Do not open AME/NUBASE, frozen R01/R02 split keys/outcomes, source PDFs, external prediction tables, or new measurements. Do not compute residuals, fit/tune a model, run a solver, score a holdout, or call any table edge a physical drip line. Keep H00 default and H01/H02 unresolved unless this descriptive metric alone cannot change that status (as predeclared).

## Interpretation and acceptance

This analysis can describe exchange overlap of finite published-model separation masks on the archived common domain. It cannot establish empirical natural geometry, causal contribution of Coulomb/CSB/CIB, independent prediction, or a new mechanism. No weighted roadmap progress is awarded by this preregistration.
