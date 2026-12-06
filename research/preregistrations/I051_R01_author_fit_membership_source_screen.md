# I051 preregistration — R01 author-published fit-membership source screen

Frozen 2026-12-06 UTC before web/source search. Thread R01/R16; hypotheses H00/H01. Follow-up to I045, I011, I018, and I045's negative author-membership finding.

## Question and scope

Check whether a primary publication, its official supplementary material, or an author/official model repository publicly supplies an exact identity-only list of the masses included in the FRDM2012 and HFB-24 fits, with sufficient edition and selection-rule information to audit model membership. Search only these two models and their original training-set claims. This is a bounded source-availability screen, not proof that no list exists and not a prediction experiment.

## Source routes and search bounds

Inspect no more than six search result pages and six primary/official destination pages in total. Use exact title/DOI and author/repository searches, prioritizing:

1. Möller et al., *Nuclear ground-state masses and deformations: FRDM(2012)*, DOI `10.1016/j.adt.2015.10.002`, publisher page and official supplementary/download links.
2. Goriely, Chamel & Pearson, *Skyrme-Hartree-Fock-Bogoliubov nuclear mass formulas: Crossing the 0.6 MeV threshold with mass precision*, DOI `10.1103/PhysRevC.88.024308`, APS page and BRUSLIB/official model description.
3. Author-maintained or publisher-linked model-data repositories specifically referenced by those records.

Record the exact query text, database/search engine, UTC date, direct destination URL, publication/source version and inspected scope. Do not follow unrelated citations or expand into competing models. Do not contact authors.

## Evidence fields and interpretation

For each candidate list, record whether it is an explicit per-nucleus identity manifest or only an aggregate count, table-domain definition, current evaluation residual table, or reconstructed predicate. A qualifying list must identify individual `(Z,N)` or nuclide keys for the actual fitted dataset and explain relevant exclusions/status rules; a matching aggregate count alone does not qualify. Record stated data edition, selection rules, version, license/access terms, and publisher/author-provided checksum where present. Do not emit full member identities in the report; if a list is found, record its source hash and a local-only handling plan for a later preregistration.

## Stop rules

Do not download or parse AME/NUBASE tables or model tables, inspect pointwise residuals/predictions, reconstruct stencils, access frozen split keys, compare outcomes, score a holdout, run solvers, or change any protocol or hypothesis. Do not infer independence from chronology, model-table coverage, residual availability, or count agreement. If no qualifying exact list is located within the bounded routes, report a negative source screen with the explicit caveat that the search is not exhaustive; retain R01 prediction block and 25%/25% progress. A newly found list requires a separate preregistration before retrieval or membership validation.
