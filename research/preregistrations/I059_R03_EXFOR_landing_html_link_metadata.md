# I059 preregistration — R03 EXFOR landing-page link metadata fallback

Frozen 2026-12-06 UTC before request inspection. Thread R03/R16; H00/H04. Follow-up to I058's access-limited result, using the same official landing page with a different client.

## Question and exact source limits

Can the official IAEA EXFOR landing-page HTML expose links to a versioned format manual or reuse/access policy that the browser renderer did not expose? Retrieve only `https://www-nds.iaea.org/exfor/` with a 2 MiB response cap. Parse only the document `<title>` and anchor `href` plus anchor text; do not print or retain body text, scripts, embedded data, or response payload. Follow at most two links, and only if the anchor clearly identifies official documentation or access/use policy hosted by IAEA, NNDC, or NEA. Record final URL, title, owner, date/version if visibly documented, and explicit reuse statements.

## Stop rules

Do not submit database searches, query EXFOR, open a record/subentry, inspect examples or numeric tables, download datasets, access frozen keys, calculate, fit, run solvers, or contact providers. If the landing page is not clearly documentation/navigation or the link list suggests embedded records/examples, stop after metadata parsing and record the limitation. If a candidate documentation page includes a data example or numeric result table, do not inspect beyond page title/URL and record it as excluded. This iteration cannot establish experimental cohort eligibility or change any gate or progress percentage.
