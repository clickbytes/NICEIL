# I085 preregistration — targeted source-code extraction of electron-binding formula and accuracy

Frozen 2026-12-06 UTC before retrieval or inspection of the arXiv source package. Thread R02/R16; H00/H02. Follow-up to I078–I081. Lead review by a fresh GPT-6 Luna medium reviewer. I080 documented that the arXiv v2 record displays CC BY 4.0 and public access; I081 stopped at page 3 when a pointwise results table appeared, leaving the formula and numerical accuracy unresolved.

## Question and acceptance criteria

Can the author manuscript's source package establish the analytic form, definition, valid charge range, reference-data provenance, and aggregate fit error for total electronic binding, without exposing or using pointwise result tables or values? A positive answer must also state whether the manuscript maps to the project's neutral-atom-to-nucleus convention. I085 only screens a literature source; it does not validate or evaluate a correction.

## Fixed source and access

- Version-specific source: `https://arxiv.org/e-print/2408.04231v2`; manuscript record: `https://arxiv.org/abs/2408.04231v2`.
- Confirm current version and displayed license from the record before retrieval. If version/license differs from I080, stop.
- Download the source archive temporarily under `/tmp`; record byte count and SHA-256; delete after extraction. Do not retain source archive or article text in Git.
- Do not inspect PDF, HTML full text, figures, tables, datasets, APS/NIST/AME data, or any result values. No formula evaluation, holdout lookup, solver, external contact, or scoring.

## Fixed procedure

1. Before source retrieval, commit a standard-library-only extractor that reads TeX from the source archive and emits only: section headings, display-math blocks matching the total-binding/model-form definition, and sentences explicitly describing fit accuracy, valid Z range, or reference calculations. It must omit all `table`, `tabular`, `figure`, `array`, bibliography and data-file content, and fail closed if included files or nested table environments make this impossible. It must not emit arbitrary surrounding paragraphs or pointwise atomic values.
2. Reviewer may inspect only the record metadata and the extractor's restricted output. Record the source archive hash, extractor hash, exact command, runtime, emitted formula/provenance/error facts, and any route or parser deviations. Paraphrase findings; do not retain article text or pointwise values.
3. If the extractor cannot isolate the requested facts without exposing prohibited content, stop with an unresolved result. Any formula calculation, uncertainty propagation, ASD/NIST data access or comparison with the frozen project set requires a separate preregistration.

## Stop rules

Stop on license/version drift, extraction ambiguity, unexpected table/figure/data content, or any output containing pointwise result values. Keep all raw paper assets temporary. No physical computation, prediction, holdout access, progress-weight change or claim of independent validation is permitted. R02 remains unscored absent a separate formula-validation protocol and an independently qualified M0/M1 comparison.
