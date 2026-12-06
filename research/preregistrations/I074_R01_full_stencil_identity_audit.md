# I074 preregistration — R01 full post-fit stencil identity audit

Frozen 2026-12-06 UTC before computation. Threads R01/R14; hypotheses H00/H01. Follow-up to I018/I019/I045. No author-confirmed model membership is available; all fit keys remain rule-derived candidates.

## Question

Can we materialize the complete identity-only S2n stencil members behind I018/I019's aggregate R01 feasibility counts, and does I018's primary `A±2` rule exclude every member of each full stencil from historical fit keys and neighbor embargo? Do not use any frozen split keys or physical outcomes.

## Frozen inputs and eligibility

Use only current local artifacts, with hashes recorded in the report:

- Original AME2003 and AME2012 files/manifests and existing I018 rule-derived fit-key CSVs.
- Existing normalized AME2026 identity/status fields (do not read mass values, uncertainties, outcomes or covariance).
- FRDM2012 and HFB-24 model-table keys only (do not read, print, or calculate from prediction values).
- Exact I018 rules for primary reconstruction: `Z,N>=8`; finite numeric unmarked historical mass-excess token for fit candidates; current `unmarked_evaluated` numeric mass status for eligible complete S2n stencils; center not in candidate training keys; center at absolute `A` distance >2 from every candidate training member.
- Exact I019 registered sensitivity: all three stencil keys absent from candidate training keys; no candidate training key in the Chebyshev-radius-1 ring around any of the three stencil keys; all three AME2026 records complete/unmarked; all three model-table predictions present by key.

The S2n identity stencil is exactly `[(Z,N,A),(Z,N-1,A-1),(Z,N-2,A-2)]`. Generate separate local-only JSONL outputs for (a) I018 center-level primary candidates, (b) I018 candidates also passing a stencil-member-level `A±2` diagnostic, and (c) I019 radius-1 sensitivity candidates, per model. Each record contains only model label, center identity, three member identities, and categorical status/presence flags. No mass, uncertainty, residual, energy, model value, fitted parameter, split assignment or outcome field may be stored or emitted.

## Reporting and storage

Store full identity-only outputs under the already ignored `external/reference_data/reconstructed_fit_sets/`; do not commit them or any source/data values. Report path, record count, SHA-256, source hashes and aggregate counts, but do not print identities in command output or the report. Validate the output counts/hashes against I018/I019 before interpreting. If an input hash or aggregate differs, stop, preserve both results, and report mismatch without tuning. No post-hoc embargo selection, model selection, solver, scoring, holdout lookup, or author contact.

## Acceptance and stop rules

This is an identity/provenance audit only. Even exact candidate lists and fully disjoint stencils do not establish authors' true fit membership. Any inability to verify full-stencil disjointness makes the corresponding I018 candidate ineligible under a full-stencil interpretation; retain the originally reported center-level count only as historical protocol output. R01 predictive gate remains closed unless independent author/source membership evidence and sufficient common support are separately established. No roadmap gate or weighted-progress changes.
