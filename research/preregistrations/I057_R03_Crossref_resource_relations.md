# I057 preregistration — R03 Crossref resource-relation metadata

Frozen 2026-12-06 UTC before request. Thread R03/R16; H00/H04. Follow-up to I056's inaccessible APS supplemental listing.

## Exact endpoint and field allowlist

Make one GET request to `https://api.crossref.org/works/10.1103/PhysRevC.105.054319`. Record UTC retrieval time, HTTP status, `Content-Length` (if present), response byte count and raw-response SHA-256. If the response exceeds 1 MiB, stop reading and record the cap event. Retain/report only `DOI`, `title`, `published`, `created`, `updated`, `relation`, `resource`, `link` (content type and URL only), and `license` URL/start/date from the Crossref `message` object. Do not print or retain abstract, author list, reference list or unrelated metadata; do not follow any returned URL.

## Question and interpretation

Does Crossref metadata associate this exact article with a distinct dataset, supplement, or other resource, and does it provide a reuse-license statement for such a resource? A missing relation or license in Crossref is only a metadata-level negative finding, not proof that no supplement or license exists elsewhere.

## Stop rules

No second endpoint, APS page/API, download, record/table, response value, schema, AME/NUBASE, frozen key, calculation, model, solver, score, or author contact. No road-map gate or percentage changes. If a link is listed, stop at the metadata; any later inspection requires a separate preregistration.
