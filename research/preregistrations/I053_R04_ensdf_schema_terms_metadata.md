# I053 preregistration — R04 ENSDF schema and reuse-terms metadata

Frozen 2026-12-06 UTC before official-source inspection. Thread R04/R14; hypotheses H00/H05. Follow-up to I044.

## Question and exact scope

Determine whether currently published official NNDC/BNL documentation is enough to (a) pin a versioned ENSDF schema contract for a future alpha-decay cohort and (b) identify explicit reuse/bulk-access terms for ENSDF and NUBASE electronic data. This is a documentation-only gate; it will not retrieve nuclear records or decide cohort eligibility.

Use at most two targeted web searches and open at most four official institutional pages in total. Prioritize direct official endpoints already identified in I044:

1. NNDC ENSDF Schema landing page: `https://www.nndc.bnl.gov/ensdf/schema/` and, only if directly linked there, one schema-contract document or version/history page.
2. NNDC ENSDF API information page: `https://www.nndc.bnl.gov/ensdf-api/` (page metadata only; do not make API requests).
3. NNDC/BNL official data-use, disclaimer, copyright or terms page found by a query limited to `site:nndc.bnl.gov` / `site:bnl.gov` and ENSDF data reuse.
4. Official AMDC NUBASE2026 landing page: `https://amdc.impcas.ac.cn/web/nubase_en.html` (only for its citation and electronic-file reuse statement).

Search queries, if needed, are fixed to: `site:nndc.bnl.gov ENSDF data reuse license terms bulk access` and `site:bnl.gov NNDC ENSDF copyright data use policy`. Do not follow third-party summaries, repositories, mirrors, or article tables.

## Allowed inspection and fields

Record access date, page title, source owner, displayed schema/version/date, explicit or absent license/reuse statement, and whether the schema contract documents field names/definitions for state identifiers, total level half-life, alpha branch or partial half-life, alpha transition energy/Q, uncertainties, provenance/source references, and evaluation status. Inspect documentation definitions only. Do not view example records, pointwise nuclear values, API responses, search snippets containing values, or any source data archive. Do not download the schema file; if a field definition is only accessible inside a downloadable schema/package, mark it unresolved.

## Stop rules

No record/API queries, table or data downloads, file extraction, source-row parsing, count/eligibility calculation, frozen-key access, model/solver, performance score, or author/provider contact. A public endpoint or beta API does not imply a reuse license. If explicit terms or field semantics are absent, report the gap and stop before extraction. No roadmap gate or percentage changes in I053.
