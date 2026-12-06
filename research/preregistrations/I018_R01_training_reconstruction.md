# I018 preregistration — 2026-12-07 UTC

## Question

Can the published FRDM2012 and HFB-24 fit-member sets be reconstructed exactly from the original AME2003/AME2012 files and the model papers' stated measured-mass selection rules, without author-supplied key lists?

## Evidence available before this preregistration

Published descriptions report 2,149 FRDM2012 fit masses from AME2003 and 2,353 HFB-24 fit masses from AME2012 with Z,N>=8. A preliminary count with the existing parser found matching counts under the rule “finite numeric unmarked mass excess and Z,N>=8”. This is a feasibility clue, not yet a membership result. Exact list generation, set differences and prediction-stencil calculations have not been performed for I018.

## Predeclared test

1. Verify raw AME03/AME12 file hashes against the local acquisition manifests and source edition labels.
2. Use an independently readable record-level parser whose result is checked against the fixed-width edition headers. The inclusion predicate is exactly: integer Z,N>=8 and raw mass-excess token is numeric and unmarked (no `#`, `*`, blank or malformed token).
3. Generate complete key sets `(Z,N,A)` for each edition and report set cardinalities, duplicate count, edge nuclei and SHA-256 of sorted key serialization. Acceptance for reconstruction requires each resulting count to equal the paper's stated fit count exactly; report this as a rule-derived candidate list, not as author-confirmed membership.
4. Check whether each model source table covers every reconstructed fit key and whether the model value fields are present, without reading any AME2026 holdout or physical score. This is a mapping check, not proof the model code ingested each value.
5. Compute only aggregate coverage counts for AME2026 evaluable parents and complete predeclared two-nucleon stencils outside each reconstructed training set, with a neighbor embargo of two units in A from training members. Do not list or inspect frozen I004 test keys, do not compute separation energies/residuals, and do not score any split. A future confirmatory preregistration must precede any detailed key release or scoring.

## Stop rules and limits

If counts fail to match, if edition hashes are unknown, or if source conventions do not distinguish measured from estimated rows, stop lineage reconstruction as inconclusive. Even exact count equality plus selection rules is documentary reconstruction, not author confirmation; preserve that limitation. Do not claim independent predictions if overlap with unrecorded inputs, evaluation machinery or neighbor data remains possible. No solver, model fit or heldout score.
