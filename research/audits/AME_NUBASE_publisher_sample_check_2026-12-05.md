# AME2026/NUBASE2026 publisher-source sample check

**Date:** 2026-12-05 UTC  
**Purpose:** P1 data validation gate: compare a reproducible random sample and table-boundary records from the imported AMDC mirror snapshots against the publisher's direct raw files.  
**Publisher files opened:** [AME2026 mass.mas26](https://www.anl.gov/sites/www/files/2026-11/mass.mas26.txt) and [NUBASE2026 nubase.mas26](https://www.anl.gov/sites/www/files/2026-11/nubase.mas26.txt).  
**Local snapshots:** AME2026 SHA-256 `31b5d160f0680dc1df4eafa36f01bfcb7777d5144a7e37321244b42c330b2f39`; NUBASE2026 SHA-256 `799a9f44904ddb83ef0e44e4313d1058f514195707aca616ed7e6789f683bd9f`.

## Selection and procedure

The random sample was selected from local data rows (excluding headers) with Python `random.Random("NICEIL-P1-audit-v1-AME")` and `random.Random("NICEIL-P1-audit-v1-NUBASE")`, five rows per source. The draw was made without replacement and sorted by source row for review. In addition, the first data row and the highest-A/highest-Z terminal row were inspected. The direct publisher tables were opened in a separate browser retrieval; source identity, mass/uncertainty fields, state identity where applicable, and `#`/`*`/spin markers were compared. The local parser audit separately verifies that every normalized row retains its exact local raw line.

The browser displays AME source lines with a six-line offset relative to the local mirror's 1-based source-line numbers because the two text renderings handle page-break lines differently. Records were matched by identity and fields, not by assuming line numbers were equal. NUBASE publisher line numbers are zero-based in the browser display and correspond to the same records as local 1-based line numbers.

## Randomly selected rows

| Source | Local source line | Publisher display line | Identity | Compared fields / marker result |
|---|---:|---:|---|---|
| AME | 392 | 386 | Z=23, N=20, A=43 (V-43) | Mass excess −17,905.311 keV, uncertainty 25.420 keV; beta energy carries `#` and remains estimated. |
| AME | 660 | 654 | Z=26, N=38, A=64 (Fe-64) | Mass excess −54,969.755 keV, uncertainty 3.647 keV; unmarked evaluated fields match. |
| AME | 1,210 | 1,204 | Z=39, N=62, A=101 (Y-101) | Mass excess −65,054.789 keV, uncertainty 7.080 keV; source row matches. |
| AME | 1,297 | 1,291 | Z=43, N=63, A=106 (Tc-106) | Mass excess −79,736.164 keV, uncertainty 1.863 keV; source row matches. |
| AME | 2,210 | 2,204 | Z=73, N=85, A=158 (Ta-158) | Mass excess −31,062.027 keV, uncertainty 47.695 keV; beta-energy `#` marker matches. |
| NUBASE | 556 | 555 | Z=14, A=44, ground state (Si-44) | Mass excess and uncertainty are marked `#`; half-life carries `#`; spin is `0+`. Estimated flags survive normalization. |
| NUBASE | 2,221 | 2,220 | Z=51, A=117, ground state (Sb-117) | Mass excess −88,640 keV, uncertainty 8 keV; spin `5/2+*`; direct-measurement marker is retained in raw field. |
| NUBASE | 3,601 | 3,600 | Z=69, A=162, ground state (Tm-162) | Mass excess −61,478 keV, uncertainty 26 keV; spin `1-*`; terminal `*` marker is retained in raw field. |
| NUBASE | 4,112 | 4,111 | Z=73, A=179, state 6 / symbol x (Ta-179) | Mass excess −47,718.5 keV, uncertainty 1.0 keV; excitation 2,639.3 keV; state code/symbol and spin `37/2+` match. |
| NUBASE | 5,148 | 5,147 | Z=88, A=212, ground state (Ra-212) | Mass excess −200 keV, uncertainty 10 keV; spin `0+`; source row matches. |

## Boundary checks

| Source | Local source line | Publisher display line | Boundary record | Compared status |
|---|---:|---:|---|---|
| AME | 38 | 32 | H-1, Z=1, N=0, A=1 | Mass excess 7,288.97108 keV; beta `*` is not calculable, not zero or missing-by-parser. |
| AME | 3,759 | 3,753 | Og-295, Z=118, N=177, A=295 | Mass excess `201302#`, uncertainty `637#`; estimated marker preserved. |
| NUBASE | 47 | 46 | neutron, Z=0, A=1, ground state | Mass excess 8,071.318071 keV; spin `1/2+*`; row identity and marker match. |
| NUBASE | 6,197 | 6,196 | Og-295, Z=118, A=295, ground state | Mass excess `201300#`, uncertainty `640#`; estimated markers and boundary identity match. |

## Result and limit

All 10 seeded random rows and four boundary rows matched the publisher's direct tables on the inspected identity, numeric values and source markers. This passes the P1 sampled source-comparison gate for the selected records and confirms the parser's selected flag handling in combination with the local raw-line round-trip audit. It is not a full-file byte comparison, a second implementation of every parser rule, an independent evaluation, or a full independent protocol audit; those broader checks remain open.
