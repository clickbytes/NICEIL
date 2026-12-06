# I075 preregistration — R01 official supplement inventory

Frozen 2026-12-06 UTC before source inspection. Thread R01/R16; hypotheses H00/H01. Follow-up to I011, I051 and I074. No author contact.

## Question and scope

Do the original publisher or author-archived records for FRDM(2012) and HFB-24 expose an official supplementary file or repository object whose metadata identifies an exact fit-membership manifest, rather than only prediction/residual tables or aggregate training counts?

This is a bounded metadata-availability screen only. It does not retrieve or inspect any supplement payload, prediction/residual values, AME pointwise rows, fitted parameters, frozen keys or holdout identities. A discovered candidate artifact is only a lead; any retrieval or content inspection requires a separate preregistration.

## Fixed source routes and stopping rules

Inspect at most these six landing records, using their publisher or author/institutional canonical pages:

1. FRDM2012 DOI record: `https://doi.org/10.1016/j.adt.2015.10.002` and its publisher landing page.
2. FRDM2012 author manuscript record: `https://arxiv.org/abs/1508.06294` (record and ancillary-file names only).
3. FRDM2012 author-repackaged data landing page: `https://www.matthewmumpower.com/data/ref/frdm2012/` (page text and link names only).
4. HFB-24 DOI record: `https://doi.org/10.1103/PhysRevC.88.024308` and its APS landing page.
5. BRUSLIB official HFB-24 landing page: `https://www.astro.ulb.ac.be/bruslib/` (page text and link names only).
6. ULB institutional record: `https://difusion.ulb.ac.be/vufind/Record/ULB-DIPOT:oai:dipot.ulb.ac.be:2013/224001/TOC` (metadata and attached-object names only).

For each reachable record, record retrieval date, URL, source owner, displayed version/date, object names/types/sizes if shown, and whether the description explicitly says the object enumerates fit members. Do not follow links to article full text, table contents, spreadsheet/CSV/ZIP/PDF payloads, or unrelated records. Stop on any rendered numerical table or prediction results. No more than six records and no search-engine result pages.

## Decision rule

A qualifying lead must be an official/publisher-linked object explicitly described as listing the exact individual nuclei used in the fit, with edition and exclusions sufficiently identified to validate later. If no such description is visible from the fixed metadata routes, record a bounded negative source-inventory result; do not infer absence beyond these routes. Keep the R01 prediction gate closed and progress unchanged. A candidate lead, if any, must receive a separate preregistration before content access or membership validation.
