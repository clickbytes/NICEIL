# I087 preregistration — bounded gzip payload identification for the arXiv source route

Frozen 2026-12-06 UTC before another source request or decompression. Thread R02/R16; H00/H02. Follow-up to I085/I086. I086 established only that the version-specific e-print response is gzip-compressed; it did not decompress the payload.

## Question and scope

Can the gzip payload be classified from at most its first 512 decompressed bytes, without reading or printing article source content? If it is a supported archive or a single gzip-compressed TeX source, prepare the I085 restricted extractor to read that format, commit the update, then use only its allowlisted output.

## Fixed source/access

- Record: `https://arxiv.org/abs/2408.04231v2`; e-print: `https://arxiv.org/e-print/2408.04231v2`.
- Reconfirm version 2 and the CC BY 4.0 link before retrieval; otherwise stop.
- Retrieve to `/tmp` only. Keep the downloaded bytes local and delete them after this iteration.

## Procedure

1. Record HTTP status, content type/length, response bytes and SHA-256. Use a standard-library gzip decompressor with a hard output limit of 512 bytes. Report only the decompressed byte count and hex signature; never print decoded bytes or text.
2. If the prefix is a recognized tar/ZIP format, member names, uncompressed sizes and checksums may be listed without reading member payloads. Stop on unrecognized/malformed content or multiple ambiguous TeX candidates.
3. If the prefix indicates a single raw TeX source compressed directly with gzip, update the I085 extractor to consume that gzip stream while retaining all restrictions. Parent must inspect and commit the code before any full source extraction. Then Luna may run only the committed extractor and inspect only its restricted stdout/stderr.
4. If the source cannot be classified safely, stop without trying alternate URLs or decompressing farther.
5. Record exact commands, runtime, hashes and limits; delete temporary response bytes.

## Stop rules

No decoded text, full TeX, PDF, HTML, table, figure, value, or result content is exposed by the format probe. Stop on version/license drift, malformed stream, unsupported signatures, or unsafe extractor output. No formula evaluation, ASD/NIST/AME data, holdout lookup, solver, scoring, external contact, progress-weight change or claim of validation. R02 remains unscored absent its separate formula and M0/M1 validation gates.
