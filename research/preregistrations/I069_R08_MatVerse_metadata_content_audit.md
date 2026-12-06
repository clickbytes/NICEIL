# I069 preregistration — R08 MatVerse catalog metadata content audit

Frozen 2026-12-06 UTC before requests. Thread R08/R16; hypotheses H00/H06. Follow-up to I068, which found static metadata exports. This is a catalog-metadata audit, not a dataset-payload audit.

## Exact requests and limits

1. Resolve the immutable MatVerse commit using `https://api.github.com/repos/usccolumbia/matverse/commits/main`. Cap response at 1 MiB; parse only commit SHA and commit timestamp.
2. At that SHA, fetch `https://raw.githubusercontent.com/usccolumbia/matverse/{SHA}/data/dataset.schema.json` with a 1 MiB cap; parse only field names and field descriptions to identify metadata fields.
3. At that SHA, fetch `https://raw.githubusercontent.com/usccolumbia/matverse/{SHA}/data/datasets.json` with a 3 MiB cap; hash the response in memory and parse only allowlisted catalog metadata: dataset identifier/title, category, property labels, sample/material/phase labels, measurement-versus-computation labels, release/version/date, access/license, source identifiers/URLs, and unit-field names. Do not retain response bodies or print fields outside this allowlist.

Filter the allowlisted metadata for `graphite`, `diamond`, `carbon`, `electrical conductivity`, `electrical resistivity`, and `transport`. Report whether any single experimental dataset entry covers both graphite and diamond transport, its version, terms, and condition fields.

## Stop rules

Do not fetch `datasets.csv`, `collection_entries.json`, source links, or any original dataset; do not follow URLs in the catalog; do not inspect numeric measurement rows, values, tables or figures. If catalog entries do not distinguish property metadata from measurements, report that limitation. No calculations, fits, classification, holdout keys, solver or author contact. No gate or weighted-progress changes.
