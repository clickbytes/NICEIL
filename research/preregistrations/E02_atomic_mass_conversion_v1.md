# E02 supplement — SEMF binding to neutral atomic mass excess

Frozen: 2026-12-06 UTC, before any E02 scoring. Parent protocol: `E01_E02.yaml` (SHA-256 `14905d707a70a1b1a31ace28981389bec9a8bc2b1e54d5d1c3b7acda257d0b45`). This supplement clarifies only the fixed-coefficient SEMF output conversion; it does not change cohort, split, estimator, metrics, or stop rules.

## Frozen convention

For integer `Z,N>=2`, let `A=Z+N` and calculate the parent protocol's SEMF binding energy `B_SEMF` in MeV. Predict neutral atomic mass excess by

`ME_pred = Z*ME_H + N*ME_n - B_SEMF - A*u_energy`,

where `ME_H = 7.28897061 MeV`, `ME_n = 8.07131713 MeV`, and `u_energy = 931.49410372 MeV` (CODATA 2022 conversion adopted by AME2026). This uses neutral hydrogen-atom mass, so electron rest masses are included consistently in the reference constituents. It treats the SEMF binding as the atomic-mass binding convention, matching the stated approximate `B≈[Z m_H+N m_n−M_atom]c²` convention in the master research brief. Do not apply a second electron-mass correction. The residual atomic electron binding-energy difference is not modeled; report this as a model-convention limitation, not as zero uncertainty.

The named constants and neutral-atom convention are supported by the AME2026 evaluation's constants and mass-conversion discussion and CODATA2022. Constants are fixed, not fitted. No conversion-constant uncertainty is propagated in primary RMSE; quote its published uncertainty and bound its scale separately. AME evaluated uncertainties remain separately reported and are not combined with SEMF discrepancy.

## Required pre-score checks

1. Algebraically round-trip from `ME_pred` back to `B_SEMF` on synthetic integer `(Z,N,B)` examples, including symmetric and neutron-rich cases, absolute error `<1e-10 MeV` in float64.
2. Independently calculate the same equation in a second implementation using `decimal.Decimal`; require agreement `<1e-9 MeV`.
3. Check neutron and hydrogen constants against AME2026 mass-excess entries within their displayed rounding; record source hashes and tolerances.
4. Confirm deterministic SHA-256 element split exactly matches E02 and that no estimated mass status enters the primary endpoint.

If any check fails, stop before reporting E02 scores and document the failure. No parameter fitting or test-dependent changes are allowed.

## Provenance

AME2026 raw `mass.mas26` SHA-256 `31b5d160f0680dc1df4eafa36f01bfcb7777d5144a7e37321244b42c330b2f39`; normalized table SHA-256 `1071b7a4eebf07f82e5f260fbd1e4f7bce7df4756c27770d70af184d16ac6acf`. References: AME2026 Part I/II and CODATA2022 as catalogued by the official Atomic Mass Data Center and NIST. This is a fixed-coefficient descriptive benchmark against an evaluated mass table, not independent experimental validation.
