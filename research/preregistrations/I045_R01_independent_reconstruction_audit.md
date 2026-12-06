# I045 preregistration — independent audit of FRDM2012/HFB-24 fit candidates

Frozen 2026-12-06 UTC before independent parsing. Thread R01/R14; hypotheses H00/H01. The audit is assigned to an independent reviewer using GPT-6 Luna medium. It validates I018's reproducible rule-derived candidate construction only; it cannot confirm the model authors' actual input rows.

## Sources and scope

Use only the archived source editions and manifests already identified in I018:

- AME2003 `external/reference_data/raw/ame2003/mass.mas03` and its manifest.
- AME2012 `external/reference_data/raw/ame2012/mass.mas12` and its manifest.
- The original FRDM2012 and HFB-24 papers / official descriptions already cited in I011/I018 for the stated fit counts and selection rules.

Do not invoke the existing `scripts/i018_reconstruct_fit_sets.py`. Independently read the edition headers and implement an independent parser for the historical tables. Do not access AME2026/NUBASE, frozen splits or keys, model prediction values, stencil coverage, or score. Do not publish full member identities. Report counts, duplicate statistics, raw-file and sorted-candidate-key SHA-256 values, parser rules and any discrepancies only. No author contact.

## Predeclared rule and checks

For each source row, parse integer Z, N and A and the raw mass-excess token using the edition's documented fixed-width layout. Candidate predicate: Z>=8, N>=8, mass excess is finite numeric and contains no `#`, `*`, blank or malformed marker. Verify raw bytes against the acquisition manifest before parsing; compare selection counts to published values 2,149 (FRDM2012/AME2003) and 2,353 (HFB-24/AME2012); report duplicate keys and sorted `(Z,N,A)` SHA-256. A match confirms reconstruction under this literal predicate, not actual author ingestion, preprocessing, weights or model-input identity.

## Stop rules

If bytes do not match manifests, edition/header interpretation is ambiguous, or the independent counts differ, stop and report failure without tuning parsing rules to match. Do not expand into current data, model values, stencils, holdout or prediction scoring. No roadmap gate or progress percentage changes automatically.
