# I006 bounded source and literature check

**Search date:** 2026-12-06 UTC. **Scope:** source-table definitions, training editions and uncertainty for FRDM2012 and HFB-24; not a systematic literature review and not a novelty search.

## Search record

Queries run:

1. `FRDM2012 masses and deformations Mumpower e_shell shell correction`
2. `HFB-24 mass model uncertainty 2014 Goriely Chamel Pearson uncertainty masses`
3. `FRDM2012 mass table e_shell beta2 beta4 mass excess`
4. `FRDM2012 global mass model training AME2003 2149 masses`
5. `HFB-24 fit 2353 AME2012 masses BSk24 BRUSLIB`

Inspected the FRDM2012 author manuscript text and table package, the machine-readable FRDM data page, the HFB-24 publication record and BRUSLIB table description, and the full ULB-hosted HFB uncertainty paper. FRDM has a reported adjustment against 2,149 AME2003 masses; HFB-24 is reported fitted to 2,353 AME2012 masses for Z,N≥8. The inspected sources did not reveal the full exact fit-member list for either model. A published HFB parameter/model uncertainty treatment exists; no directly comparable FRDM uncertainty distribution was established for this table pair.

Source records: [S-0004](../../sources/S-0004.md), [S-0005](../../sources/S-0005.md), and [S-0006](../../sources/S-0006.md).

## Source definitions and limits

- FRDM2012 source describes `e_shell` as the shell-plus-pairing correction. Do not equate it with HFB `Edef`.
- FRDM source table reports mass excess in keV and deformation parameters. `frdm_resid` is described relative to AME2020 measured entries and was not used.
- HFB-24 table provides model energies, deformations, and mass values in its own convention. Published fit RMS is aggregate calibration error, not per-nucleus prediction uncertainty.
- The source webpages enable public download and request citation, but no explicit redistribution license was identified. Full table data remain in the ignored local source directory; the repository contains code, source hashes and aggregates only.

## R02 convention finding

The 2026 mirror/triplet-energy paper, inspected as a full arXiv manuscript, defines the doublet coefficient as `b=ME(Tz=+1/2)-ME(Tz=-1/2)` and the triplet coefficient as half the extreme mass-excess difference. With `Tz=(N-Z)/2`, atomic masses, and `B(Z,N)=Z m_H+N m_n-M_atom(Z,N)`, the frozen project endpoint for the first mirror key with Z<N satisfies

`ΔB = B(Z,N)-B(N,Z) = -2 Tz (ME_H-ME_n) - ΔME`.

AME2026 gives `ME_H-ME_n=-782.34699 keV`. Therefore `ΔB` is not simply `-b` for the stated mass convention. Atomic-electron binding conventions can affect the precision of the conversion and need an explicit choice. This finding is a proposed future amendment only; the frozen R01/R02 preregistration v1.0.1 was not modified and no R02 score was computed.

## Sources

- Möller et al. (2016), FRDM2012: [DOI 10.1016/j.adt.2015.10.002](https://doi.org/10.1016/j.adt.2015.10.002).
- Goriely, Chamel & Pearson (2013), HFB-24: [DOI 10.1103/PhysRevC.88.024308](https://doi.org/10.1103/PhysRevC.88.024308).
- Goriely & Capote (2014), HFB mass extrapolation uncertainties: [DOI 10.1103/PhysRevC.89.054318](https://doi.org/10.1103/PhysRevC.89.054318).
- Sarma et al. (2026), mirror and triplet differences: [DOI 10.1093/ptep/ptag191](https://doi.org/10.1093/ptep/ptag191), full preprint [arXiv:2410.00765](https://arxiv.org/abs/2410.00765).

This bounded pass supports source-field and sign-convention statements only. It does not show that no other work or model table exists and supports no novelty claim.
