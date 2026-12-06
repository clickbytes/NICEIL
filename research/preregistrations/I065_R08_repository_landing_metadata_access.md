# I065 preregistration — R08 repository landing-page metadata access

Frozen 2026-12-06 UTC before HTTP requests. Thread R08/R16; hypotheses H00/H06. Follow-up to I064. This audit attempts to confirm DataCite terms and minimal dataset metadata through repository landing pages only.

## Exact URLs and limits

Request only these pages, with a 1 MiB response cap and 20-second timeout each:

1. `https://www.frdr-dfdr.ca/repo/dataset/bc1778f0-396f-33d6-fbc7-5fef910b9e80`
2. `https://entrepot.recherche.data.gouv.fr/citation?persistentId=doi:10.57745/5LWG4S`

Parse only HTTP status, final URL, content type, response byte count and hash; HTML title; and explicitly allowlisted page metadata (`citation_title`, `citation_doi`, `citation_public_url`, `DC.title`, `DC.identifier`, `DC.rights`, `license`, OpenGraph title). Do not print general descriptions, abstracts, file URLs, or embedded page state. Determine only whether landing metadata confirms a license, dataset version, and measured-property/sample-condition fields at a summary level.

## Stop rules

Do not follow links, enumerate file names, download data files, inspect rows/tables/figures or embedded numeric examples, or submit API/database queries beyond these two page GETs. If a response exceeds the cap, is not a metadata landing page, or appears to include numeric records, stop that URL and record the limitation. No calculations, fitting, solver, holdout access, author contact, or gate/progress changes.
