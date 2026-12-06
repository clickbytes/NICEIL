# I044 preregistration — R04 alpha-decay source metadata audit

Frozen 2026-12-06 UTC before searches. Thread R04; hypotheses H00/H05. This is a metadata-only feasibility audit following I043. It will assess whether a future alpha-channel benchmark can be built from versioned evaluated data with unambiguous state, endpoint, evaluation status, Q-value lineage and access terms.

## Exact searches and source limit

Run at most four targeted searches using exactly:

1. `NNDC ENSDF schema data license terms reuse bulk download`
2. `ENSDF manual alpha decay partial half-life record format data fields`
3. `NUBASE2026 explanation table half life flags estimated limits format`
4. `NNDC ENSDF retrieval API archive download access terms`

Inspect at most four official documentation/schema records. Do not inspect article result tables, pointwise nuclear values, example records or local AME/NUBASE/ENSDF records. Do not download data archives, access frozen keys, calculate labels or eligibility counts, or contact providers/authors. Record the exact edition, persistent identifier or URL, page/section inspected, access/licensing statement (including absence), and schema-level semantics only.

## Frozen checks and stop rules

Check availability of state identifiers, ground/isomer distinction, measured/evaluated/estimated flags, half-life limits and uncertainties, total-versus-partial decay lifetime semantics, alpha branch/intensity, source references, and associated Q-values. Determine whether each field can be linked without assuming that total lifetime equals alpha partial lifetime or that Q is independent of the target. No model or outcome performance review is included.

Deliver a go/no-go for defining a source-auditable cohort in a later preregistration. If access terms or endpoint semantics remain unclear, stop before extraction and keep H05 untested. No roadmap gate or progress percentage changes.
