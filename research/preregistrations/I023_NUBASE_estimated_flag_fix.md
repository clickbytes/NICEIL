# I023 preregistration — NUBASE `estimated` field correction

Date: 2026-12-06 UTC. Research thread R14. Hypothesis H00.

## Finding and objective

The blinded I012 source audit reports that `scripts/parse_nubase.py` computes the derived boolean `estimated` by searching for `#` in dictionary objects returned by `numeric_token`, rather than searching their raw tokens. This iteration will correct that metadata derivation while retaining the source field objects and their individual statuses.

## Predeclared test

Before code changes, inspect the parser and existing tests, then add regression cases where each relevant field category has and lacks a `#`: mass excess, mass-excess uncertainty, excitation, excitation uncertainty, and raw half-life. The derived boolean must be true if any declared field's raw value contains `#`, false otherwise, and must not alter any parsed values or source-status mapping. Run the focused test, regenerate normalized NUBASE from the pinned raw source, run the full import audit and `python3 build.py --check`, and record hashes. Confirm I004 frozen manifest, assignments, and pair-candidate hashes remain byte-identical; do not read held-out outcomes.

## Inputs and constraints

- Raw NUBASE2026 SHA-256: `799a9f44904ddb83ef0e44e4313d1058f514195707aca616ed7e6789f683bd9f`.
- Current parser source and test are the tracked versions at preregistration commit.
- No physical scores, solver, or holdout inspection. Preserve frozen split artifacts even if the corrected normalized table hash changes; record the new hash and any manifest-input mismatch rather than rewriting the frozen manifest.
- Keep `NICEIL_LEGACY_NUCLIDES.md` and original NCE-SIM untouched. This is an import-metadata fix, not a physical model change.

## Stop rule

If the field meaning cannot be determined from the source/parser schema, or if correction changes parsed numerical values or key membership, stop and report before broad regeneration. Do not silently rewrite split files or their manifest.
