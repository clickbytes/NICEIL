# I064 preregistration — R08 DataCite metadata for graphite candidate datasets

Frozen 2026-12-06 UTC before API requests. Thread R08/R16; hypotheses H00/H06. Follow-up to I063's inaccessible repository landing pages. Metadata-only audit; no experiment or novelty review.

## Exact endpoints and allowed fields

Retrieve only these DataCite REST API records, each with a 1 MiB response cap and 20-second timeout:

1. `https://api.datacite.org/dois/10.57745/5LWG4S`
2. `https://api.datacite.org/dois/10.20383/101.0216`

Parse/record only HTTP status, final URL, response byte count and SHA-256, plus the allowlisted metadata: DOI, title, publisher, publication year, version, dates, resource type, rights list, related identifiers, landing URL, and whether machine-readable files are enumerated. Do not retain response bodies or print author abstracts/descriptions or file URLs/content.

## Stop rules

Do not follow landing/file URLs, inspect dataset rows/files, query materials, open numeric examples, calculate, fit or score. If either API returns non-metadata or the response exceeds the cap, stop that endpoint and record it. Treat license metadata as evidence only for the specific record/release it explicitly names. No gate or weighted progress change is allowed.
