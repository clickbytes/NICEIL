# I048 preregistration — R06 source-package metadata audit

Frozen 2026-12-06 UTC before metadata requests. Thread R06/R14. Follow-up to I047. Goal: determine whether the 2026 low-resolution-force data artifact and the candidate consistent chiral NN+3N release have a versioned, licensed, reproducible metadata package suitable for a later same-observable NN versus NN+3N comparison.

## Exact source endpoints and field allowlist

Use only these metadata endpoints; do not use general web search:

1. `https://zenodo.org/api/records/21130503` — retain only record `id`, `doi`, `conceptdoi`, `version`, `created`, `updated`, `publication_date`, `metadata.title`, `metadata.publication_date`, `metadata.version`, `metadata.license`, `metadata.related_identifiers`, and each `files[]` entry's `key`, `size`, `checksum`, `version_id`, `links.self` (do not follow), and `links.download` (do not follow).
2. `https://export.arxiv.org/api/query?id_list=1911.04955` — retain only `id`, `published`, `updated`, `title`, `journal_ref`, `doi`, `version` identifiers and submission metadata; do not fetch source or PDF.
3. Crossref exact-title metadata endpoint for the Hüther article (resolve its DOI from the arXiv `journal_ref`/Crossref metadata; request only `DOI`, `title`, `publisher`, `published`, `created`, `relation`, `link` MIME types/URLs, and `license` URL/start/date). Do not open article links or supplemental files.

No more than these three source records. Record UTC retrieval time, HTTP status, returned version, and SHA-256 of the raw JSON responses. Raw JSON may contain descriptions/abstracts: retain locally only if necessary to hash, but print/report only the allowlisted fields and exclude description/abstract text. Do not fetch any file URLs.

## Frozen checks and stop rules

Assess whether Zenodo publishes a dataset version, explicit license, file list/sizes/checksums and a data/code relation; and whether the 2020 paper has a public supplement/data relation with its own license/version. Determine only from metadata whether either source advertises paired NN-only and NN+3N predictions for a common observable. Filenames/titles may be used, but do not infer paired contents from names alone.

Do not download or inspect data files, run numerical calculations, compare values, inspect AME/NUBASE, access frozen keys, run a solver or contact authors. If metadata is insufficient to certify an exact matched comparison, mark the candidate not yet eligible and specify the next source-only step. No roadmap gate or progress percentage changes.
