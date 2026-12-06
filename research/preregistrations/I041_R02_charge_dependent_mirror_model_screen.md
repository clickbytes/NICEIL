# I041 preregistration — targeted screen for charge-dependent mirror-mass model pairs

Frozen 2026-12-06 UTC before searches. Research threads R02/R16; H00/H02. This is a bounded primary-literature screen following I033; it does not reuse any I033 candidate as a passing result.

## Question and frozen candidate rule

Search for published, same-state ground-state mirror binding-energy calculations that publish a matched M0/M1 pair: M0 is one specified charge-independent strong interaction plus physical Coulomb; M1 is the same setup with established CSB/CIB terms added, all other model settings held fixed. Candidate must provide numerical outputs for both variants and have no calibration/tuning on the evaluated pair. Reuse the eligibility rule in `research/preregistrations/R01_R02_symmetry_v1.md`; do not open the frozen key/outcome artifacts or claim eligibility by memory/count.

## Search plan

Run at most four targeted searches with these exact strings:

1. `"mirror displacement energies" "without CSB" nuclear interaction Coulomb`
2. `"same Hamiltonian" Coulomb CSB CIB mirror nuclei binding energy calculations`
3. `nuclear density functional mirror displacement energies charge symmetry breaking Coulomb-only predictions table`
4. `ab initio mirror energy differences charge-dependent chiral interaction Coulomb CSB CIB mass predictions comparison`

Inspect methods and data-availability/appendix metadata for no more than four primary candidates. Record title, DOI/arXiv ID, model/interaction family, whether same-state M0/M1 outputs and uncertainty metadata are reported, calibration description, access terms and inspection level. Search-result abstracts and aggregate published claims may be encountered, but do not transcribe numerical performance claims or inspect pointwise prediction tables, frozen split/key files, AME/NUBASE outcomes or NICEIL outputs. If the interface exposes forbidden table values in a snippet, stop that source inspection and record the exposure.

## Stop and pass rule

A candidate advances only to a later preregistered identity-only schema/availability check if metadata and methods establish the paired model structure, numerical row-wise outputs, matching ground-state endpoint and no tuning on the target. It does not qualify for R02 scoring without an independent later protocol that verifies exact frozen-pair coverage, model lineage, licensing and untouched holdout. No solver, data download, crosswalk, coverage calculation, prediction value extraction or scoring in I041. If no candidate meets even the screen-level rule, record bounded negative result and keep R02 unscored. No novelty inference and no weighted roadmap progress.
