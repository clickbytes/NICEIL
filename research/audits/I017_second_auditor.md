# NICEIL / I017 independent follow-up audit / 2026-12-07 UTC

## Scope

Independently verify the I017 NUBASE2026 mass-excess status correction from the pinned raw table; check all normalized mass statuses, compare the corrected normalized hash, and determine whether any frozen I004 mirror-pair eligibility flag changes because of the 19 missing ground-state mass fields. I did not import or call NICEIL parser/audit code. I did not read mass values, covariance values, physical outcomes, or score a holdout. Frozen files were not edited and no commit was made.

## Independent method and exact commands

A separate standard-library Python implementation was written at `/tmp/niceil_i017_independent.py`. It opens raw `nubase.mas26` directly, skips comments/empty rows, takes A from columns 1–3, Z and state from 5–8, state symbol from column 17, and classifies mass excess from columns 19–31 (`line[18:31]`) by lexical content: whitespace → `blank`; `#` → `estimated`; numeric text → `numeric`; `*` → `not_calculable`; any other nonblank token → `other`. It independently checks normalized status metadata against the raw source status by source line. For pair impact it reads only I004 candidate pair identities, the frozen eligibility booleans, and NUBASE ground-state mass-status category. It never uses the pair's mass values or outcomes.

```sh
sha256sum external/reference_data/raw/nubase2026/nubase.mas26 \
  external/reference_data/normalized/nubase2026.jsonl \
  external/reference_data/splits/r01r02_v1/frozen_manifest.json \
  external/reference_data/splits/r01r02_v1/nuclide_assignments.jsonl \
  external/reference_data/splits/r01r02_v1/mirror_pair_candidates.jsonl \
  research/preregistrations/R01_R02_symmetry_v1.0.1.md
python3 /tmp/niceil_i017_independent.py
```

The parser source is not committed; the executable artifact remains in `/tmp`. Its reported lists of missing row identities are included in the command output when rerun.

## Input and artifact hashes

| Artifact | SHA-256 | Result |
|---|---|---|
| Pinned raw NUBASE2026 `nubase.mas26` | `799a9f44904ddb83ef0e44e4313d1058f514195707aca616ed7e6789f683bd9f` | 802,683 bytes; 6,197 lines |
| Corrected normalized `nubase2026.jsonl` | `4250be6419b99798ba0efe79ee2850d9f303af68c11b17ed850d039c55d2adc5` | Matches I017 hash; 6,151 rows |
| Frozen I004 manifest | `b1e2c82b45aaf3b0271dd0682e274176709d621d6537dc069ecd59abcd1a837e` | unchanged |
| Frozen I004 assignments | `a20d4c2da89cc1ac0e77e72b2469c11fc59a421f439cefa3bc31cf69a4278b2f` | unchanged |
| Frozen I004 mirror candidates | `aa4d077a5ec33131feae765216b35e38f5806c5dec9462793be73566637cd793` | unchanged |
| Frozen R01/R02 preregistration v1.0.1 | `b12f547c307ecad7ec93fc3e6f487ebf14fd0897419e93a39ae10c8666ebff25` | unchanged |

## Full-file status result

The independently parsed source has 6,151 unique ground/isomer/level/resonance/IAS rows and no duplicate identity keys. Its mass-excess token counts are:

| Raw token class | Count |
|---|---:|
| Blank | 19 |
| Numeric, unmarked | 4,708 |
| Estimated `#` | 1,424 |
| Other (`*` or malformed nonblank) | 0 |
| Total | 6,151 |

All 6,151 normalized rows map to an exact raw source line. Independently mapped status to normalized field status with zero mismatches; exactly 19 normalized rows have `mass_excess_keV.status = blank` and `mass_excess_source_status = missing`. The corrected normalized hash matches I017 exactly.

## Frozen I004 pair and eligibility check

The frozen pair candidate file contains 250 pairs / 500 member records. I read only each pair's A and two Z identities, its stored eligibility and post-embargo booleans, and the corresponding normalized NUBASE ground-state status category. All 500 ground-state keys were found. Across pair members there are 383 numeric mass statuses and 117 estimated `#` statuses; there are zero blank/missing statuses.

- Frozen-rule eligible candidates: 32 pairs, unchanged.
- Scoring eligible after embargo: 17 pairs, unchanged.
- Frozen pairs touching any of the 19 missing mass-status records: 0.
- Previously eligible pairs whose eligibility would change under the corrected missing status: 0.

Thus the status correction changes metadata for 19 NUBASE rows, but no I004 mirror-pair candidate, eligibility decision, embargo status, or split assignment changes. This is a key/eligibility audit only; it is not evidence that the I004 frozen dataset remains valid against the corrected normalized hash. The existing frozen manifest still pins the prior normalized input and must remain unchanged, as the I017 primary iteration correctly records.

## Limitations and conclusion

This independent review confirms the I017 status mapping and eligible-pair impact against raw columns. It does not independently reconstruct every normalized NUBASE field, validate AME covariance or any physics result, or make the original I004 key freeze a corrected-input freeze. I009/I017/frozen files were not modified. No holdout outcome or mass value was inspected. No commit was made.

Result: **I017 status correction independently verified; no eligible I004 mirror pair changes.** Separate project validation status remains under the project's own gate and is not changed by this report.
