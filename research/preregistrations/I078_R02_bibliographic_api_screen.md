# I078 preregistration — R02 bibliographic API screen for electron-binding corrections

Frozen 2026-12-06 UTC before search. Thread R02/R16; H00/H02. Follow-up to I013/I071/I072. Search conducted by GPT-6 Luna medium. No author or NIST contact.

## Question and scope

Can bibliographic metadata APIs identify a primary, non-SRD source for a total electronic-binding correction formula that may provide an explicit validity range, provenance, and accuracy/uncertainty statement? This is a source-discovery screen only; it does not qualify or evaluate any formula. NIST ASD remains the traceable method source, but its data reuse permission is unresolved.

## Fixed access route and limits

Use at most three metadata-only API queries and inspect at most four returned records, prioritizing:

1. Crossref works API for exact DOI/title metadata and scholarly resource relations.
2. arXiv Atom API for title/author/abstract/revision metadata; do not open PDF, HTML full text, TeX source, ancillary files, or export full paper content.
3. OpenAlex works API for bibliographic identifiers and open-access/location/license metadata only.

Search concepts: total electronic binding energy, total electron binding, atomic binding-energy correction, and uncertainty/accuracy of a published formula. Record exact API URL/query, retrieval date, record title/DOI/version, source owner, abstract-level relevance, access/license metadata, and whether an official methods-only route is discoverable. Do not retain raw API payloads.

## Stop rules

Do not use a search-result renderer, browser full-text renderer, PDF, article HTML, table, dataset, ASD query/output, or pointwise atomic/nuclear values. Do not calculate formula values for any element, infer accuracy from printed digits, score models, inspect holdout keys, or change I008/R02. If an API returns pointwise values or a numerical table in a field, stop processing that record and record the exposure. If a candidate is found, it remains a lead only; separate preregistration is required before methods-level content inspection or formula validation.

## Decision rule

A qualifying discovery lead must be a primary/officially archived source whose metadata establishes an equation/formula paper and provides a stable source/version route; the API screen cannot pass the formula accuracy gate. If no such lead is identified within the bound, record a bounded negative source-discovery result and leave R02 unscored. No roadmap gate or percentages change.
