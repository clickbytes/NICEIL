# I017 preregistration — 2026-12-07 UTC

## Scope

Correct and audit the NUBASE mass-excess status classification reported in I009 after the independent I012 reviewer found records with blank mass excess marked `unmarked_evaluated`.

## Predeclared test

For every normalized NUBASE2026 row, map the parsed source token status as follows: `estimated`→`estimated_marker`, `numeric`→`unmarked_evaluated`, `blank`→`missing`, `not_calculable`→`not_calculable`, `invalid`→`invalid`. Recreate normalized output deterministically from the pinned raw source; report the count of each category and source hash. The parser-level audit must assert correspondence between field status and source-status category, so a wrong cross-field mapping fails. Confirm the frozen I004 manifest, assignment file, pair candidate file, and frozen preregistration hashes remain unchanged; do not regenerate or score keys and do not read held-out outcomes.

## Limits

This repairs classification metadata only; it does not validate scientific evaluation values or independent prediction status. I012 reviewer report is not blinded and does not independently recompute every normalized field. No validation gate or progress percentage is awarded automatically.
