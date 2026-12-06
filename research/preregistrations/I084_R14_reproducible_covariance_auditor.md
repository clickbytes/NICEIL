# I084 preregistration — reproducible independent AME covariance auditor

Frozen 2026-12-06 UTC before reading the raw member header or writing the audit code. Thread R14/R02; H00/H02. Review led by a fresh GPT-6 Luna medium reviewer with no prior I083 audit context. This follow-up addresses I083's deleted temporary scripts and parser-layout consultation.

## Question and acceptance criteria

Can a durable, standalone audit program derive the AME covariance row schema and unit from the raw archive header/source file itself, then independently compare every raw record to the pinned SQLite import without consulting the production parser?

Pass requires: (1) the audit code is committed before it is executed; (2) reviewer reads only the archive member's header lines to learn field count/meaning/unit, not production parser/audit code or the normalized database; (3) the committed Go parser uses standard library only and checks archive hash, one expected member, ZIP CRC, data row parsing, unique pair keys, finite values, diagonal/lower-triangle counts and canonical digest; (4) a committed Python standard-library comparator streams SQLite read-only and computes the same canonical digest over source line, pair codes, exact float64 bits, and raw line; (5) aggregate counts, pinned source/database hashes, raw-header unit and canonical digests match with no row output.

## Fixed inputs and handling

- Raw local-only archive: `external/reference_data/raw/ame2026_covariance/covariance.zip`, SHA-256 `be0368c4bcd813916e2c1bb586feb9e285507dabe169a55203d252ea2f723f04`.
- Normalized local-only DB: `external/reference_data/normalized/ame2026_covariance.sqlite3`, SHA-256 `77fda8ba8c247a0736f0a21a4e441b890d2bab34f14b3267cb2aebad64ab1cc6`.
- Access terms state no explicit redistribution license; use locally and do not commit source rows or derived rows.
- Commit only code and aggregate-only reports. No raw identifiers, values, canonical row streams, or database extracts are retained.

## Procedure

1. Fresh reviewer may inspect only the ZIP listing and first five header lines of `covariance.mas26`. Do not inspect `scripts/parse_ame_covariance.py`, prior covariance reports, or SQLite. Derive and document the field/unit schema from that header. If the header does not establish schema/unit, stop and retain I083's limitation.
2. Write exactly two reusable files: `scripts/audit_ame_covariance_independent.go` and `scripts/compare_ame_covariance_independent.py`. Both must output only aggregate counts, pinned hashes, a canonical digest, and error status. Do not execute them yet.
3. Parent reviews the exact code diff. Commit the code before any audit execution.
4. After the commit, execute `go run scripts/audit_ame_covariance_independent.go <raw.zip> | python3 scripts/compare_ame_covariance_independent.py <sqlite.db>`. The Go process handles only the raw ZIP; Python reads only the Go aggregate JSON and the SQLite DB read-only. Report the exact command and software versions.
5. No archive row or SQLite row may be printed. No source/DB data is modified, and no data values are used for physical analysis.

## Stop rules

Stop on format ambiguity, source hash/CRC drift, parsing rejects, duplicates, non-finite values, any digest/count mismatch, database mutation risk, or unexpected data exposure. Do not use production parser code or reports as the source specification. Do not inspect holdouts, calculate physical outcomes, score, or change roadmap weights automatically. This validates raw-to-normalized import integrity only, not the scientific covariance values or every downstream uncertainty calculation.
