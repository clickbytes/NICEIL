# E02 supplement v1.1 — correction to frozen mass-excess constants

Date: 2026-12-06 UTC. Supersedes only the numerical constants in `E02_atomic_mass_conversion_v1.md`; all equations, cohorts, splits, metrics and stop rules remain unchanged. The v1 supplement was committed before scoring as `f39bfbc` (SHA-256 `59996850a73e9e855de94312a1ae952c69941df4b318f5d5ad5aff786f5867ae`). Its preregistered hydrogen constant failed the required AME2026 record check, so no benchmark score was computed under v1.

Use the exact unmarked AME2026 neutral-atom entries, converted from keV to MeV:

- hydrogen-1: `ME_H = 7.28897108 MeV`, raw row 38;
- neutron: `ME_n = 8.07131807 MeV`, raw row 37.

The conversion factor remains `u_energy = 931.49410372 MeV`, adopted from CODATA2022 in AME2026. Hashes: raw `mass.mas26` `31b5d160f0680dc1df4eafa36f01bfcb7777d5144a7e37321244b42c330b2f39`; normalized file `1071b7a4eebf07f82e5f260fbd1e4f7bce7df4756c27770d70af184d16ac6acf`. Formula remains `ME_pred = Z*ME_H + N*ME_n - B_SEMF - A*u_energy`.

This edition-specific constant choice is frozen before any score. The source is an evaluated mass table, so its H/n entries and all AME targets share the evaluation provenance; describe the benchmark as a table reproduction/diagnostic, not independent prediction validation. Future changes require a new version and no test-dependent tuning.
