# I083 preregistration — R14 full independent AME2026 covariance import audit

Frozen 2026-12-06 UTC before reading the raw covariance payload or normalized database. Thread R14/R02; H00/H02. Review led by GPT-6 Luna medium. The source terms did not state redistribution permission; all work stays local and no source rows are committed.

## Question and acceptance criteria

Can an independent implementation verify the entire AME2026 covariance ZIP-to-SQLite import against the raw source, including archive identity, record count, unique pair identities, diagonal/lower-triangle counts, line provenance, and exact parsed float values?

A pass requires: (1) raw ZIP SHA-256 matches the pinned manifest; (2) exactly one expected member and valid CRC; (3) independent Go parser accepts all data records after the documented header, with no duplicate pair keys, non-finite values or unregistered row rejections; (4) independent raw and SQLite canonical digests match for all records, including ordered pair codes, source line, exact IEEE-754 value bits, and raw-line bytes; (5) aggregate counts/units agree with the pinned import metadata. This verifies import integrity only, not covariance scientific validity or independent physical validation.

## Fixed inputs and data handling

- Raw local-only archive: `external/reference_data/raw/ame2026_covariance/covariance.zip`, pinned SHA-256 `be0368c4bcd813916e2c1bb586feb9e285507dabe169a55203d252ea2f723f04`, expected 9,840,759 bytes.
- Normalized local-only database: `external/reference_data/normalized/ame2026_covariance.sqlite3`, pinned SHA-256 `77fda8ba8c247a0736f0a21a4e441b890d2bab34f14b3267cb2aebad64ab1cc6`.
- Expected aggregate metadata: 1,112,286 records, 1,491 diagonal records, 1,491 unique nuclide codes, zero lower-triangle violations, unit `(10^-9 u)^2`.
- No external requests, raw row identities, or covariance values may be printed, retained in the repo, or used to compute a holdout score.

## Independent procedure

1. In a separate temporary directory, write a standalone Go parser using only the standard library (`archive/zip`, `bufio`, `strconv`, `crypto/sha256`). Do not import or call `scripts/parse_ame_covariance.py`, existing reports, or normalized database during this first pass. Check the raw hash/size, ZIP member/CRC, header/data parse, duplicate pair keys, finite values, diagonal and lower-triangle counts. Produce only aggregate counts and a canonical digest; do not emit identities/values.
2. Freeze the raw-pass summary to a temporary file before opening the normalized SQLite DB.
3. Independently stream SQLite rows ordered by `source_line` and compute the same canonical digest from stored codes, source line, float64 bit pattern and exact raw-line bytes; compare digests and row counts. Verify no database row is missing/extra. Do not query or print individual rows.
4. Delete temporary scripts and summaries after recording hashes/aggregate results. Report deviations and exact commands; do not update the existing database or parser.

## Stop rules

Stop on source hash/CRC mismatch, unexpected archive member, parser ambiguity, any unexplained row rejection, duplicate, non-finite value, digest mismatch, or license/access concern. Do not repair or reparse production data during this iteration. Do not claim independent validation of physical covariance accuracy, units beyond the declared header/specification, or all AME uncertainty conversions. No R02/R01 scoring, holdout lookup, external contact, or progress change is automatic.
