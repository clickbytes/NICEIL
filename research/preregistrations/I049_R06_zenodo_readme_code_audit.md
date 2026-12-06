# I049 preregistration — R06 Zenodo documentation/code-only audit

Frozen 2026-12-06 UTC before file retrieval. Thread R06/R14. Follow-up to I048. The Zenodo metadata identifies an explicitly CC BY 4.0 artifact and lists `README.md` (1,364 B) and `scripts.zip` (35,262 B), alongside large output archives. This iteration inspects only the two small documentation/code files to determine whether the artifact schema can substantiate a paired NN-only/NN+3N comparison.

## Exact files and limits

Use Zenodo record DOI `10.5281/zenodo.21130503`, record ID `21130503` (metadata response SHA-256 in I048). Retrieve only the file-content endpoints for the exact keys `README.md` and `scripts.zip` listed by that API. Verify the byte count and Zenodo-published MD5 before opening. Record local SHA-256 as well. Do not retrieve `data.zip`, `plots.zip`, any other files, or a new API output route.

Inspect README prose, archive member names, and source-code definitions/headers only. Do not execute code, print arrays or embedded result tables, compute derived nuclear quantities, or inspect data contents. Determine whether identifiers, fields, model variants, common observables, interaction/settings lineage, uncertainty representation, and reproduction commands are documented. Do not treat script capability or filenames as proof that results are paired or complete.

## Stop rules

If package structure/lineage is not explicit from these files, mark it insufficient and stop; no data archive access in this iteration. No AME/NUBASE, frozen keys, solver, scoring, author contact, or progress/gate change.
