# I086 preregistration — format-only recovery for the arXiv source route

Frozen 2026-12-06 UTC before another request to the arXiv e-print endpoint. Thread R02/R16; H00/H02. Follow-up to I085, which stopped because the returned bytes were not recognized as tar/gzip. No paper source member was opened in I085.

## Question and scope

What container format and member layout does the version-specific arXiv source route return? If the container is safely identifiable, can the committed I085 extractor be adapted to that format and then extract only the predeclared formula/aggregate-method facts?

## Fixed source/access

- Record: `https://arxiv.org/abs/2408.04231v2`; source: `https://arxiv.org/e-print/2408.04231v2`.
- Reconfirm v2 and the displayed CC BY 4.0 link before retrieval; otherwise stop.
- Source response remains temporary and local. Do not fetch PDF or HTML full text, figures, external tables or data.

## Procedure

1. Retrieve the version-specific response to `/tmp`. Record HTTP status, content type/length when provided, byte count and SHA-256. Inspect only the first eight bytes for container signature.
2. If a recognized ZIP/tar archive is identified, list member names, uncompressed sizes and checksums only; do not read any member contents. Do not extract files to disk.
3. If one unambiguous TeX source member is present and the format is supported, update the I085 standard-library extractor to support that container while preserving all I085 output restrictions. Parent reviews and commits any code change before any member content is read. Then Luna runs only the committed extractor and reads only its restricted output.
4. If the response is HTML/error content, the type is ambiguous, the archive has multiple candidate TeX files, or dependencies/opaque data prevent safe extraction, stop and report unresolved. No automatic alternate endpoint or format guessing.
5. After the attempt, delete temporary response bytes. Record commands, versions, hashes, deviations and bounded conclusions in the iteration report.

## Stop rules

No TeX member content may be printed by a format probe. Stop on any unexpected content, archive corruption, version/license drift, ambiguous layout, or output that could expose pointwise results. No formula evaluation, ASD/NIST/AME values, scoring, holdout access, solver, external contact, progress-weight change or claim of validation. R02 remains unscored absent its separate validation gates.
