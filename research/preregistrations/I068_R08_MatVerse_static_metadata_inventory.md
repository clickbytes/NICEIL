# I068 preregistration — R08 MatVerse static metadata inventory

Frozen 2026-12-06 UTC before request. Thread R08/R16; hypotheses H00/H06. Follow-up to I067's inaccessible JavaScript directory.

## Exact endpoint and allowed output

Request only `https://api.github.com/repos/usccolumbia/matverse/contents/data?ref=main` with a 1 MiB response cap and 20-second timeout. Parse/record HTTP status, final URL, response byte count and SHA-256, plus each returned item's `name`, `path`, `type`, and `size` only. From those fields, identify whether a catalog metadata JSON/CSV export is present and its path/size. Do not fetch any listed file.

## Stop rules

Do not inspect file contents, dataset rows, numerical properties or source payloads; do not make a separate API request, follow a download URL, query MatVerse or its search API, or access the original datasets. If the endpoint is unavailable or exceeds the cap, stop and record the result. No calculations, fits, holdout access, solver, author contact, or gate/progress changes.
