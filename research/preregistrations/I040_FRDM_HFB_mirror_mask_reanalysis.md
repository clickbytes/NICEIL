# I040 preregistration — corrected-hash FRDM/HFB mirror-mask reanalysis

Frozen 2026-12-06 UTC before reading atlas values. Research threads R01/R02/R14; hypotheses H00/H01/H02. This is a new iteration after I038 stopped under its own hash-mismatch rule and I039 corrected the documentation typo. I038 remains immutable as a failed preregistered attempt.

## Historical report correction

Append a short scope note to I038 documenting that, during diagnosis, only the CSV header field names were read after the HFB hash mismatch was present but before the mismatch was recognized. No data rows or coordinate, separation-energy, prediction or outcome values were read. Do not edit the I038 preregistration or change its result.

## Inputs and provenance

Use only `research/outputs/i006/pointwise_atlas.csv` (SHA-256 `1c04c5bf68faaa51d25a164a362e786cbcd931da35964f66d78cdb51847ec344`) generated from FRDM2012 `external/reference_data/model_audits/i003/frdm2012.json` (SHA-256 `35e8582edb40e04af16e31c5f71bb7167b0f74ed45fb8d041ec0faf81d0fc8e9`) and HFB-24 `external/reference_data/model_audits/i003/hfb24-dat` (SHA-256 `23ced4dcf37a9ba7a06130dce16f9148a17e4591118857c6779e3ff06a76f63e`). The corrected HFB hash is supported by the original I006 preregistration, I006 source-audit code, the I038 hash-only output, and the I039 erratum. Verify every hash before reading values. If any mismatch remains, stop before reading the CSV header or any row.

## Frozen analysis

On raw integer `(Z,N)`, separately for FRDM2012 and HFB-24 define `M2={S2n>0,S2p>0}` (primary), `M1={S1n>0,S1p>0}`, and `M_all={S1n>0,S1p>0,S2n>0,S2p>0}` (sensitivities). Only complete required stencils are usable; missing is never zero. For each mask define `D*` as keys with an existing reflected key `(N,Z)` and complete required observables at both keys. Report full common-domain size, mirror-complete support size, categorized exclusions, and source-table-edge-distance bins on `D*`.

For each model/mask on `D*`, calculate positive-set exchange Jaccard `J=|M ∩ swap(M)|/|M ∪ swap(M)|`, `eta=1−J`, and integer numerator/denominator. Also compute this metric for the subset where both a key and its reflected key are at least two cells from that model's table edge. If the denominator is zero, report NA. No p-values, confidence intervals, or causal attribution; the model tables have no comparable pointwise uncertainty and no matched Coulomb/CSB ablation.

## Prohibitions and interpretation

Do not fetch external files, open source tables except for hash verification, read AME/NUBASE, access any frozen R01/R02 split keys/outcomes, fit/tune, run a solver, score, or make pointwise outputs public. Keep new pointwise results local/ignored; commit only this preregistration, code, aggregate counts/hash and report. This describes finite published-model masks only; it cannot establish empirical natural geometry, a physical boundary, predictive independence, causal Coulomb/CSB/CIB effects or a new mechanism. Keep H00 default and H01/H02 unresolved; no weighted gate is passed.
