# Preregistration: R01/R02 physical symmetry and boundary analysis
> **Amendment record:** The base protocol at [R01_R02_symmetry_v1.md](R01_R02_symmetry_v1.md) was frozen with SHA-256 `bd61eae7408e74c2ffa10afd909d605105c5bbaea79546eca9835de62fd61d6d` and generated the initial key manifest. This version corrects the propagation note: the covariance term for the mass difference is `C11+C22-2C12`; uncertainties in frozen mass constants must be propagated separately when available, or intervals labeled conditional on fixed constants. No pair-eligibility rule, split, metric, model contrast, falsification rule, or outcome was changed. The correction was made before any physical score or endpoint was computed.

**Version:** 1.0.1 (amendment)  
**Amended:** 2026-12-05 UTC, after key freeze and before any R01/R02 physical metric is computed  
**Threads / hypotheses:** R01/H01 and R02/H02; H00 is the default explanation; H12 is not tested by this preregistration  
**Prior-art record:** [R16_R01_R02_2026-12-05.md](../literature/R16_R01_R02_2026-12-05.md)  
**Data edition:** AME2026 and NUBASE2026; source files and parser reports are recorded in `data/inputs.tsv` and `external/reference_data/` (the latter is ignored by Git).

This amended document restates the frozen protocol and key-generation rules with the uncertainty clarification above. It contains no R01/R02 physical scores or model-comparison outcomes. The abstract Gaussian experiment E07 is separate and cannot count as nuclear evidence.

## Questions and falsifiable claims

- **R01/H01:** Is the bound-nucleus boundary, defined by explicit separation-energy masks, robust across existing mass-model families and stable in physical integer ((Z,N)) coordinates? The null is that apparent shape/symmetry depends on binding criterion, known interactions, model family, or domain cutoff.
- **R02/H02:** Do evaluated mirror-pair binding-energy differences and existing calculations show residual structure after Coulomb and established CSB/CIB contributions are accounted for? The default is that known physics and model/data uncertainty suffice.
- No affine axis optimization, plot-window normalization, learned coordinate transformation, or symmetry-maximizing parameter choice is permitted. Raw ((Z,N)), (A), and (T_z=(Z-N)/2) remain the physical coordinates.

## Frozen source records and eligibility

1. Use AME2026 `mass.mas26` values as **evaluated atomic masses/mass excesses**, not as a claim that every unmarked value is a direct measurement. A `#` value is estimated and excluded from the primary measured/evaluated comparison; `*` is not calculable and remains missing. Do not replace missing or estimated values with legacy HTML values.
2. Use NUBASE2026 ground-state records only (`state_code=0`, empty `state_symbol`) to identify spin/parity/isospin labels. Preserve original strings. Normalize only one terminal `*` in the spin field, which the NUBASE header identifies as directly measured. A `#`, `?`, parenthesized assignment, or blank spin field is not an exact known assignment and is excluded from the primary mirror-pair set. If isospin (T) is encoded in the field, require the entire normalized field to match across the pair; do not infer missing (T).
3. R02 primary candidates are each mirror pair exactly once, with (A) equal, ((Z,N)leftrightarrow(N,Z)), and (Z<N), both present in AME2026 and NUBASE2026, both mass-excess statuses `unmarked_evaluated` with finite values and uncertainties, and both exact normalized spin/parity/isospin fields equal. A pair with unavailable covariance is ineligible; no independence approximation is allowed.
4. R01's AME reference pool consists of AME2026 primary ground-state rows with finite evaluated mass excesses. The primary two-nucleon mask is (S_{2n}>0) and (S_{2p}>0). (S_{1n}>0) and (S_{1p}>0) are predeclared sensitivity masks. Every term in each separation energy must be in-domain, unmarked, and available; do not impute values. Propagate mass uncertainty with AME covariance. Negative, zero, missing, and boundary-truncated cases stay distinct.
5. Model predictions are not included in the frozen AME/NUBASE reference pool. Before scoring, select and archive at least two comparable published global mass-model tables with versions, licenses/access terms, fit-domain/training data and full hashes (candidate families: FRDM and a specified HFB/EDF table). Do not train or tune on the final test block. If comparable tables or lineage information cannot be established, R01 remains unscored.

## Physical conventions and metrics

### R01 boundary

- Coordinates and grid units: integer proton and neutron counts, (Z,N\in\mathbb{Z}_{\ge0}); report both axes in nucleons. Do not infer a physical edge from the edge of a table.
- For model or evaluated atomic masses, use internally consistent atomic-mass formulas. (S_n(Z,N)=[M(Z,N-1)+m_n-M(Z,N)]c^2); (S_p(Z,N)=[M(Z-1,N)+m_H-M(Z,N)]c^2). Two-particle separation energies use the corresponding ((N-2)) or ((Z-2)) daughter and (2m_n) or (2m_H). Use one frozen constants edition and document it before computation. Cross-check formulas against the selected edition's reaction-energy table on records with unambiguous fields.
- Primary bound mask: strict (S_{2n}>0\land S_{2p}>0); sensitivity masks: strict (S_{1n}>0\land S_{1p}>0), and neutron-only/proton-only versions reported separately. This operational definition is not a lifetime, fission-stability, or universal existence criterion.
- Primary geometric endpoints: (a) symmetric-difference count of each model's mask and its fixed reflection ((Z,N)\mapsto(N,Z)), reported with domain and denominator; (b) median absolute normal displacement in nucleons between the boundary and that fixed reflection over their common, non-truncated range. No fitted axes. Also report model-to-model boundary displacement, model spread, uncertainty interval, common-domain fraction, and truncation flags.
- A boundary segment touching the available model-table edge, AME grid edge, or missing-data edge is `boundary_truncated` and not scored as a closed physical contour. Expand/crop comparisons only to a declared common in-domain region. Do not interpret finite-table closure as matter's limit.

### R02 mirror pairs

- Define `B(Z,N)` from AME2026's evaluated binding-energy-per-nucleon column multiplied by A, or recompute it from the same atomic masses and frozen constants after validating agreement with that column. The primary signed endpoint is `ΔB = B(Z,N) - B(N,Z)` for Z<N, in keV. It is an evaluated mirror binding-energy difference, not itself a pure strong-interaction observable.
- Propagate its AME mass uncertainty from the covariance matrix: for equal A, the mass-dependent variance of the difference is C11+C22-2C12. Propagate uncertainty in frozen mass constants separately when available; if constants are held fixed, label the reported interval as conditional on those values. AME covariance is stored in (10^-9 u)^2; convert with the frozen u*c^2 constant and preserve full precision until final reporting. Never substitute zero covariance for a missing entry.
- Primary comparison is paired held-out RMSE of published model predictions for ΔB. (M_0): the same specified charge-independent strong interaction with physical Coulomb included. (M_1): that same interaction and Coulomb contribution plus the published charge-symmetry-breaking and charge-independence-breaking (CSB/CIB) terms. The terms and model code/table must be identified before scoring. The E00 SEMF with Coulomb is a didactic baseline only, not a competitive microscopic M0. No project-specific interaction term is added.
- Report signed residuals, RMSE, median absolute residual, uncertainty-standardized residuals, and paired per-A-block bootstrap intervals. Primary contrast is ΔRMSE = RMSE((M_1)) - RMSE((M_0)); lower values favor M1. Use 10,000 bootstrap resamples of test A-blocks, seed `20261205`. Model and observation uncertainties must be stated separately; if model uncertainty is unavailable, do not label a standardized residual calibrated.
- Where a published calculation does not provide predictions for the exact eligible ground-state pair, it is outside the primary score. Do not substitute excited-state MED/TED values or transfer sd-shell values to other mass regions.

## Model hierarchy and corrections

- **M00 / algebraic control:** E00's λ=0 SEMF exactly imposes (Z\leftrightarrow N) exchange on its chosen symmetric grid. This verifies algebra/code only and is explicitly not physical evidence.
- **M0 / physically relevant null:** an existing calculation with charge-independent strong interaction and physical Coulomb. The model family, parameterization, version, domain, and data lineage must be frozen before scoring.
- **M1 / known-correction model:** same M0 setup plus published CSB/CIB interactions with no fit to the held-out test block. A comparison is allowed only if all other model settings are held fixed or any differences are explicitly modeled.
- **Descriptive reference:** AME2026/NUBASE2026 records and covariance, with evaluated, estimated, and missing statuses kept separate. The frozen dataset is not a prediction benchmark independent of the global AME evaluation; shared evaluation inputs and common mass-model lineage are reported as limitations.

## Split, leakage, and freeze procedure

1. Assign every AME2026 isotope row to an (A)-block (b=\lfloor A/10\rfloor). Compute `slot = int(SHA256("NICEIL-R01R02-v1|Ablock=<b>")[:16], 16) mod 10`; slots 0–5 are calibration, 6–7 validation, 8–9 final test. All isobars, mirror partners, and records in one A-block inherit the same split.
2. For each adjacent pair of A-blocks whose split labels differ, define boundary (A_*=10(b+1)). Embargo all reference rows with (|A-A_*|\le2). This guards neighboring-isotope separation-energy calculations from crossing split boundaries. For a test observable requiring any mass row in another split or embargo, exclude the observable from scoring and record the reason.
3. Keep all eligible R02 mirror partners together by construction. Check duplicate ((Z,N,A)), duplicate NUBASE ground states, duplicate pair IDs, and exact input SHA-256s. For later theoretical predictions, record each model's own training/calibration nuclides and exclude overlap with the final test; if that lineage cannot be checked, report a descriptive comparison only.
4. Generate deterministic row assignments and candidate pair keys only after this document is saved. Record the parser/code/input/preregistration hashes and key counts in an immutable manifest under ignored `external/reference_data/splits/`. Do not calculate ΔB, separation-energy masks, geometry metrics, residuals, or model scores during the freeze step.
5. Because AME2026 is a globally evaluated table, this A-block split prevents direct isotope/pair overlap and some adjacent-(A) leakage but cannot make its evaluated masses independent of shared experiments or evaluation machinery. Do not call it independent validation. Final test metrics require provenance-aware model holdouts and a second-party audit.

## Negative controls and falsification rules

- Negative/control records: E00 λ=0 must be labeled as built-in symmetry; repeat all geometric calculations in raw ((Z,N)); report the predeclared single-particle masks and uncorrected/full model variants; report eligible non-mirror same-A, same-spin records separately as a specificity control when such records exist (never pool them into the mirror primary score).
- **R01 falsification:** if symmetry/shape measures change materially with the predeclared separation-energy mask, model family, or expanded common domain; if the boundary remains table-truncated; or if the effect is not stable in raw ((Z,N)), do not claim a robust natural geometry. A result that appears only after axis choice or plotting transform fails by definition.
- **R02 falsification:** if the paired test-block 95% interval for ΔRMSE does not lie wholly below zero, the declared evidence does not show that the known CSB/CIB correction improves held-out mirror predictions over M0. If M1 improves, that supports the established correction only; it is not evidence for a new mechanism. Any remaining residual is a model/data residual until independently replicated and shown to survive known-systematic review.
- Stop without a physical score if required covariance is missing, models are incomparable, provenance/licensing is unresolved, test outcomes influenced model selection, or the test split cannot be kept untouched. Report exclusions and failures.

## Acceptance and analysis order

1. Validate frozen manifest and split membership without reading physical outcomes.
2. Complete primary literature review of the chosen global and mirror-model tables; freeze their versions and lineages.
3. Check constants/formulas on published AME reaction-energy entries and independently verify selected records.
4. Run calibration analyses; use validation blocks only to check the predeclared procedure. Freeze all code/configuration and hashes.
5. Compute final test metrics once. Report coverage, missingness, uncertainty, negative controls, and all exclusions alongside results.

No expensive solver is authorized by this protocol. The existing published model tables may be compared only after the data, model lineage, access terms, and analysis code are frozen.
