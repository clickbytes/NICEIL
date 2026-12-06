# I050 preregistration — R06 data.zip central-directory metadata only

Frozen 2026-12-06 UTC before archive access. Thread R06/R14. Follow-up to I049. The Zenodo metadata lists `data.zip` (1,130,658,367 bytes; publisher MD5 `7f40d6b79b2caece95ca6715b9f56a8b`) under CC BY 4.0, but its README and plotting code do not establish whether the archive contains paired NN-only/NN+3N products.

## Exact endpoint and byte limits

Use only `https://zenodo.org/api/records/21130503/files/data.zip/content`, corresponding to the exact `data.zip` record entry in I048. Send a single HTTP Range request for the final at most 1 MiB to locate the ZIP end-of-central-directory record. If the central directory lies outside that range, a second Range request may fetch only the exact central-directory interval, capped at 1 MiB; total bytes transferred across both requests may not exceed 2 MiB. Require HTTP 206 and a valid `Content-Range`; if the server ignores Range, returns the full object, exceeds either cap, or the ZIP directory cannot be parsed within the limit, stop without reading the response body further.

Parse ZIP/ZIP64 directory metadata only: member paths, compression method, compressed/uncompressed sizes, CRC32 and offsets. Do not fetch/decompress any member, read any member contents, infer physical results from sizes, or access `plots.zip`, `scripts.zip` or other source files. Record request headers/status/ranges, metadata bytes SHA-256, parser/runtime version, and directory summary. Do not compare datasets, compute observables, inspect AME/NUBASE/frozen keys, or run code contained in the archive.

## Frozen interpretation and stop rules

Treat file names as clues only. A matching NN/NN+3N pair may be considered only if the directory explicitly identifies both variants and a shared observable; lack of such names is not proof of absent pairing. No data eligibility, solver, score, or roadmap gate can be declared from directory metadata alone. If still ambiguous, keep R06 candidate unqualified and ask for a later preregistration before any member payload is inspected.
