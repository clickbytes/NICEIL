# I081 preregistration — R02 methods-only review of arXiv:2408.04231v2

Frozen 2026-12-06 UTC before PDF retrieval. Thread R02/R16; H00/H02. Follow-up to I078–I080. Review led by GPT-6 Luna medium.

## Question and acceptance criteria

Does the CC BY 4.0 author manuscript arXiv:2408.04231v2 provide a formula for the total electronic binding correction matching the neutral-atom-to-nucleus convention, with traceable provenance and a quantitative fit-error/uncertainty statement?

A source can pass only if the methods text explicitly defines the total binding observable, gives its analytic form and valid Z range, identifies its reference calculations/data, quantifies fit error separately from comparison with NIST values, and maps to the I008/I013 conversion convention. Comparative claims such as “more accurate than NIST” without a numerical error bound do not pass.

## Fixed access and inspection procedure

1. Retrieve only `https://arxiv.org/pdf/2408.04231v2` after checking the version-specific CC BY 4.0 record in I080. Store temporarily under `/tmp`; record byte count and SHA-256, then delete after inspection. Do not retain the article in the repository.
2. Record `pdfinfo` metadata (page count only). Extract one page at a time, starting at page 1. Inspect at most four pages total, stopping at the first page containing a table of pointwise results, numerical outcome list, or figure with values not needed to define the formula. Do not extract later pages after that stop. If the accuracy statement is not within the allowed pages, report unresolved.
3. For each page, retain only the methods/equation/definition and explicit error text needed for the predeclared criteria. Do not transcribe table entries, pointwise atomic values, or any Z-specific correction. Do not copy article text beyond short factual fragments; paraphrase in the report.

## Stop rules

No ASD queries/rows, AME values, frozen keys, holdout outcomes, model scores, solver, formula evaluation, author contact, or full-text HTML/TeX inspection. If the PDF is unavailable, has changed hash/version, or a results table/figure appears before all criteria can be assessed, stop and mark the lead unresolved or failed. No R02 gate or progress change is automatic; even a source pass would require a separately preregistered formula validation before any numerical correction or budget calculation.
