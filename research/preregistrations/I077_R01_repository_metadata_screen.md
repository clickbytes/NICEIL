# I077 preregistration — R01 repository metadata screen for archival fit lists

Frozen 2026-12-06 UTC before search. Thread R01/R16; H00/H01. Follow-up to I011, I051, I075 and I076. No author contact.

## Question and scope

Do official bibliographic/repository metadata records linked to the FRDM2012 report number `LA-UR-15-26310` or the original HFB-24 publication identify an archived file explicitly containing the exact individual nuclei used in the fit? The search is limited to repository discovery metadata; it is not an inspection of model results or data payloads.

## Fixed routes and limits

Use at most three exact-title/report-number metadata searches and inspect at most four official or publisher-linked records, prioritizing:

1. U.S. DOE OSTI metadata for FRDM2012 report `LA-UR-15-26310` and any linked report metadata.
2. Publisher/Crossref/DataCite metadata relations for FRDM2012 DOI `10.1016/j.adt.2015.10.002` and HFB-24 DOI `10.1103/PhysRevC.88.024308`.
3. Official ULB/BRUSLIB institutional repository metadata for the HFB-24 record.

Record exact queries, date, canonical URL, owner, record/version identifiers, visible related-object names/types/sizes/license and whether a record explicitly identifies an individual fit-member list. Do not follow any link to full text, table, supplement contents or payload. Stop if a source renderer exposes pointwise numerical output.

## Decision and stop rules

A qualifying lead must be an official/publisher-linked object explicitly described as listing the exact fitted nuclei, with AME edition and exclusions sufficiently identified for later audit. Aggregate counts, prediction tables, residuals, source-code bundles without an explicit membership manifest, and broad criteria alone do not qualify. If no lead is found, record the bounded negative result, retain the I011 and R01 prediction gates as closed, and do not claim exhaustive absence. A discovered lead requires a separate preregistration before retrieval or content access. No holdout keys, solver, scoring or physical outcome access.
