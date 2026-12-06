# I006 preregistration — FRDM2012/HFB-24 descriptive disagreement atlas and R01 v2 audit

**Written:** 2026-12-06 UTC, before new computations.  
**Threads / hypotheses:** R01, R14, R16 / H00, H01, H02.  
**Question:** Can the shared FRDM2012/HFB-24 table domain be described without selection on agreement, and does it provide an independent basis for a predictive R01 v2 test?  
**Scope:** descriptive model disagreement and data/provenance coverage only. No solver, frozen-holdout scoring, or claim that either model is truth.

## Predeclared data and domain

Use the local source snapshots previously audited in I003:

- FRDM2012 JSON: `external/reference_data/model_audits/i003/frdm2012.json`, expected SHA-256 `35e8582edb40e04af16e31c5f71bb7167b0f74ed45fb8d041ec0faf81d0fc8e9`.
- HFB-24 fixed-width table: `external/reference_data/model_audits/i003/hfb24-dat`, expected SHA-256 `23ced4dcf37a9ba7a06130dce16f9148a17e4591118857c6779e3ff06a76f63e`.
- FRDM provenance record: I003 source audit; original table is Möller et al. (2016), DOI [10.1016/j.adt.2015.10.002](https://doi.org/10.1016/j.adt.2015.10.002). HFB-24 is Goriely, Chamel & Pearson (2013), DOI [10.1103/PhysRevC.88.024308](https://doi.org/10.1103/PhysRevC.88.024308). HFB uncertainty methods are checked against Goriely & Capote (2014), DOI [10.1103/PhysRevC.89.054318](https://doi.org/10.1103/PhysRevC.89.054318).

The atlas domain is every `(Z,N)` key present in both tables, including points where a required daughter is missing in one or both models. It must not be restricted to complete stencils or to disagreements. For every domain parent retain `Z,N,A`, `(N−Z)/A` (undefined at A=0), parity class, per-model available separation energies, status of each missing stencil, model differences when both values exist, agreement/disagreement class, provenance, source-table edge distance, and completeness-edge distance. Compute `S1n,S1p,S2n,S2p` consistently from each model's atomic mass excess using AME2026 neutron and hydrogen mass excesses `8071.31807` and `7288.97108 keV`; retain full decimal precision until serialization.

The directional label is per observable: both positive, FRDM-only positive, HFB-only positive, both nonpositive, or unavailable. Also retain a primary joint-bound classification requiring both neutron and proton two-particle separations strictly positive. Missing is never zero. Table-edge distance is the minimum integer distance to the rectangular limits of that model table; completeness-edge distance is the Manhattan distance to the nearest missing point in the complete common 2n stencil mask, and is explicitly a grid diagnostic, not a physical boundary.

## Predeclared descriptions

1. Report full-domain and complete-case counts side by side. Give disagreement numerator/denominator for each observable and for the joint 2n mask, including all complete common-domain control points. Report source-table and completeness-edge counts separately.
2. “Near zero” means `|S| ≤ 1.0 MeV`; repeat the description at 0.5 and 2.0 MeV. This is a descriptive threshold, not an uncertainty interval.
3. Tabulate disagreement by parity (`even-even`, `even-odd`, `odd-even`, `odd-odd`), asymmetry bins (equal-width bins fixed in code from −1 to +1 in 0.1 increments, with empty bins retained), distance to nearest main magic number among 2, 8, 20, 28, 50, 82, 126 (separate neutron and proton distances), separation-energy margins, available deformation descriptors, and available Coulomb descriptors. Report `N=184` separately as a predicted possibility, not as an established magic closure.
4. Report FRDM `e_shell` only under its source meaning, shell-plus-pairing correction. Do not equate it with HFB `Edef`. Deformation fields are model-specific descriptors. Do not invent a Coulomb descriptor if the source tables contain none.
5. All associations are descriptive; correlation does not separate causes. Do not convert global RMS into per-point uncertainty or assert that model differences exceed error. Available HFB parameter/model uncertainty treatment is documented; no comparable FRDM uncertainty distribution was identified in the checked source, so no calibrated cross-model significance is allowed.

## R01 v2 feasibility audit

Without reading or scoring the frozen test outcomes, distinguish a nuclide's presence in a historical AME edition from its inclusion in a model's fit. Use the already archived AME2003/AME2012 tables, model source papers, and any accessible published training lists. Revisit later measured/evaluated records only as a provenance/coverage audit. For v2A (prediction of separation masks), count full 1n/1p and 2n/2p stencils available for candidate chronological holdout observations in each model, excluding all fit/training overlap and adjacent-isotope leakage. For v2B (geometry), count only candidate regions with comparable model predictions, complete common neighborhoods, and a declared edge margin. Do not open the frozen holdout, change its assignments, or compute physical holdout metrics.

## R02 sign/convention audit

Check `Tz=(N−Z)/2`, the sign relationship among mass excess, binding energy difference `ΔB=B(Z,N)-B(N,Z)`, and the IMME `b` coefficient. State the mapping separately for `T=1/2` and `T=1`; check whether atomic-electron binding corrections affect the intended precision. This is a protocol audit only. Do not amend or score the frozen R02 protocol in this iteration. Any correction needed for future scoring requires an explicit dated amendment before that scoring.

## Reproducibility and stop rules

Implement a standard-library script with deterministic JSON/CSV outputs. Save full pointwise output only under ignored `research/outputs/i006/`; Git may contain code, hashes, preregistration, aggregate summaries and report, not a copy or pointwise export of source tables because explicit redistribution licenses were not identified. Include synthetic unit tests for formulas, classification, missingness and edge distance; verify same-run byte identity and reproduction of I005 aggregate counts/input hashes. Verify the frozen I004 manifest hashes and counts remain unchanged without opening holdout values.

Do not run solvers. Stop any inferential R01 v2 claim if training lineage, comparable uncertainty, or complete validation/test stencils are unavailable. Keep Q-0001 open and the dominant hypothesis unchanged; prepare a proposal only. Keep implementation/independent-validation progress at 15%/10% unless a fixed roadmap gate is actually met.
