# NICEIL / I012 independent second-auditor report / 2026-12-06 UTC

## Scope and independence boundary

This is a separately implemented, standard-library-only parser and full-file reconciliation of the I009 AME2026/NUBASE2026 source-import audit. I did not import or call any parser from `scripts/`, did not alter I009, and did not inspect or score a frozen R01/R02 holdout. I checked the preregistration `research/preregistrations/I011_I013_lineage_models_v1.md`, AGENTS.md, the I009 report and aggregate, local source manifests, and the published-format descriptions before writing the parser. The parser source was developed as `/tmp/niceil_i012_independent.py` and is not committed; commands and reconstruction logic are recorded below.

This audit is a distinct implementation/procedure. It is not a blinded audit: the primary report and expected aggregate were available before I began. I therefore report an independent full-file recomputation with a reproducible publisher-source sample, not a blinded replication.

## Sources, versions and access

Raw tables were fetched directly from the official Atomic Mass Data Center (AMDC) download links, not copied from the preexisting normalized data:

- AME2026: `https://amdc.impcas.ac.cn/masstables/Ame2026/mass.mas26`, official edition page `https://amdc.impcas.ac.cn/web/masseval.html`.
- NUBASE2026: `https://amdc.impcas.ac.cn/masstables/Ame2026/nubase.mas26`, official edition page `https://amdc.impcas.ac.cn/web/nubase_en.html`.

The official pages identify AME2026 as Chinese Phys. C 50 (2026) 120002/120003 and NUBASE2026 as Chinese Phys. C 50 (2026) 120001. Both request citation of the original papers rather than electronic files. I found no explicit file redistribution license; files were kept in temporary storage and not added or redistributed.

Commands:

```sh
curl -L --fail --silent --show-error https://amdc.impcas.ac.cn/masstables/Ame2026/mass.mas26 -o /tmp/niceil_ame_publisher.txt
curl -L --fail --silent --show-error https://amdc.impcas.ac.cn/masstables/Ame2026/nubase.mas26 -o /tmp/niceil_nubase_publisher.txt
wc -c /tmp/niceil_ame_publisher.txt /tmp/niceil_nubase_publisher.txt
sha256sum /tmp/niceil_ame_publisher.txt /tmp/niceil_nubase_publisher.txt
cmp -s /tmp/niceil_ame_publisher.txt external/reference_data/raw/ame2026/mass.mas26
cmp -s /tmp/niceil_nubase_publisher.txt external/reference_data/raw/nubase2026/nubase.mas26
python3 /tmp/niceil_i012_independent.py
```

Argonne's direct publisher URLs referenced by the previous sample report returned HTTP 403 to this command-line fetch; the official AMDC download endpoint was reachable. It is the same evaluation center's published machine-readable edition. The four public edition/download pages explicitly label the versions and file formats.

| Source | Bytes | Direct-source SHA-256 | Existing local raw SHA-256 | Byte comparison |
|---|---:|---|---|---|
| AME2026 `mass.mas26` | 453,558 | `31b5d160f0680dc1df4eafa36f01bfcb7777d5144a7e37321244b42c330b2f39` | same | exact |
| NUBASE2026 `nubase.mas26` | 802,683 | `799a9f44904ddb83ef0e44e4313d1058f514195707aca616ed7e6789f683bd9f` | same | exact |

## Independent parser design

The temporary parser uses only Python standard library (`collections`, `hashlib`, `json`, `random`, `pathlib`). It does not import any NICEIL code.

- AME: reads the four leading integer fields by explicit slices, tokenizes the trailing fixed-layout region independently, and classifies numeric tokens as blank, `*`/not-calculable, `#`/estimated, numeric or invalid. Record identity is `(Z,N)`; it checks `A=Z+N` through the source fields and checks uniqueness.
- NUBASE: uses the ranges described in the official file header, slicing A, Z/state, mass excess/uncertainty, excitation/uncertainty, and retaining state symbol. Record identity is `(A,Z,state-code,state-symbol)`; it checks uniqueness.
- For every existing normalized row, it independently checks that the normalized row's source number points to the exact raw source line. This checks source-row identity, not agreement of every normalized field value.

The code emitted a typo (`ames` versus `names`) on the first attempt; I corrected the temporary script before running the audit. No project files were affected by that failed run.

## Full-file recomputation and comparison

| Metric | AME2026 independent | I009 | NUBASE2026 independent | I009 |
|---|---:|---:|---:|---:|
| Raw lines | 3,759 | 3,759 | 6,197 | 6,197 |
| Data records | 3,723 | 3,723 | 6,151 | 6,151 |
| Unique keys | 3,723 | 3,723 | 6,151 | 6,151 |
| Duplicate keys | 0 | 0 | 0 | 0 |
| Rejected data records | 0 | 0 | 0 | 0 |
| Z range | 0–118 | 0–118 | 0–118 | 0–118 |
| A range | 1–295 | 1–295 | 1–295 | 1–295 |
| Mass excess `#` estimated | 1,036 | 1,036 | 1,424 | 1,424 |
| Mass excess unmarked numeric | 2,687 | 2,687 | 4,708 | 4,708 |
| Mass excess blank | 0 | 0 | 19 | 19 |

AME source classifications also independently give beta-energy fields: 2,376 numeric, 1,052 estimated, 295 `*`. NUBASE excitation energy independently gives 2,091 numeric, 318 estimated, 3,723 blank, and 19 invalid (the 19 are blank source columns that the project's token helper classifies `invalid` rather than `blank` in this column path). Excitation uncertainty gives 2,091 numeric, 318 estimated, 3,742 blank. These are field-level statuses and must not be interpreted as rejected rows.

I009's broad NUBASE `estimated_any` count is 1,424 because it defines the mass-source status from mass excess; my independent check finds `#` somewhere in 1,903 records (including half-life, excitation and other fields). This is a scope difference, not a mass-flag mismatch. AME has 1,301 records with a `#` somewhere versus 1,036 mass-excess markers; again, the mass status itself agrees.

All 3,723 and 6,151 normalized rows point to exact source lines. This agrees with I009's full-file identity claim. This check does not independently validate every normalized numerical value or all parser semantics; the independent parser produced its own mass and marker tallies directly from raw files.

## Deterministic publisher-source sample

The independent random sample uses `random.Random("NICEIL-I012-independent-v1-" + edition)` and samples five raw data records without replacement, then sorts by source line. Additional first and last data records are included. Direct AMDC text files downloaded above are byte-identical to local raw snapshots, so all listed rows are present in the official full tables. Selected primary fields and identity were manually checked against the direct source text.

### AME2026

| Local/source line | Key (Z,N,A) | Field check |
|---:|---|---|
| 628 | (21,40,61) | Sc-61; `#` in mass excess/uncertainty and related fields retained |
| 2,595 | (72,109,181) | Hf-181; numeric mass excess −47,403.257 keV, uncertainty 0.865 keV |
| 2,891 | (75,126,201) | Re-201; `#` estimated mass excess retained |
| 2,988 | (91,116,207) | Pa-207; estimated mass excess; beta field `*` not calculable |
| 3,165 | (90,131,221) | Th-221; numeric mass excess 16,939.397 keV, uncertainty 7.501 keV |
| 37 | (0,1,1) | First row / neutron; mass excess 8,071.31807 keV |
| 3,759 | (118,177,295) | Last row / Og-295; estimated marker retained |
| 38 | (1,0,1) | H-1; beta field `*` not calculable |
| 86 | (6,6,12) | C-12; mass excess zero |
| 42 | (3,0,3) | Li-3; estimated marker and uncertainty retained |

### NUBASE2026

| Local/source line | Key (A,Z,state,symbol) | Field check |
|---:|---|---|
| 3,359 | (154,60,1,m) | Nd-154 isomer m; excitation 1,297.97 keV and half-life 2.95 μs |
| 4,152 | (180,73,4,q) | Ta-180 level q; excitation 4,172.2 keV |
| 4,270 | (184,69,0,blank) | Tm-184; mass estimate/uncertainty `#` and excitation blank |
| 5,346 | (223,83,0,blank) | Bi-223; estimated mass and half-life marker; spin estimate `#` |
| 6,178 | (289,115,0,blank) | Mc-289; estimated mass marker |
| 47 | (1,0,0,blank) | First row / neutron ground state |
| 6,197 | (295,118,0,blank) | Last row / Og-295; estimated mass and half-life |

## Discrepancies, limitations, and conclusion

No record-count, unique-key, mass-excess status, source-hash, or raw-line identity mismatch was found. A potential interpretation mismatch was resolved: an all-fields `#` count differs from the mass-excess estimated count because marker scopes differ. The official raw files exactly match the existing local snapshots.

The audit is **independent full-file recomputation with non-blinded sample**, not a blinded second review. It does not establish that the source evaluation is scientifically correct, that every normalized field has been independently re-derived, or that I009's all-column parser semantics are fully validated. I009 should remain unchanged. The separate validation status should remain open unless the project owner decides this non-blinded but independent audit satisfies the preregistered second-auditor gate; this report itself does not change validation progress.

## Artifacts

- Temporary independent parser: `/tmp/niceil_i012_independent.py` (not committed; stdlib only).
- Temporary direct publisher files: `/tmp/niceil_ame_publisher.txt`, `/tmp/niceil_nubase_publisher.txt` (not committed).
- Existing official snapshots: `external/reference_data/raw/ame2026/mass.mas26`, `external/reference_data/raw/nubase2026/nubase.mas26`.
- I009 aggregate reviewed read-only: `research/audits/I009_full_import_2026-12-06.json`.

No holdout was read or scored. No project parser or test suite was run. No project files other than this requested report were changed by the audit; no commit was made.
