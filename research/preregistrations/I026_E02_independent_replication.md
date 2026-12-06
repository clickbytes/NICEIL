# I026 preregistration — independent E02 aggregate replication

Frozen 2026-12-06 UTC before replication. Reproduce the fixed-coefficient SEMF E02 aggregate from the pinned AME2026 normalized input, using a distinct pure-Python `decimal.Decimal` implementation. Do not edit/readjust the primary script or output. No model selection, tuning, or new test split.

Inputs: normalized AME2026 SHA-256 `1071b7a4eebf07f82e5f260fbd1e4f7bce7df4756c27770d70af184d16ac6acf`; primary output SHA-256 `dc1fc4bedddf6ae66afaba17da75fa18fedcd28009e42e0f4fc0a5890b34868f`; primary script SHA-256 `ab0ae5e34b5cf5ee27c9382d1870cbf7b5090d6e34e3f8180ed92d5dc848bece`.

Independent implementation must parse input rows, apply E02 predicates and SHA-256 element split afresh, calculate SEMF using Decimal fractional powers, and produce per-split N/MAE/RMSE/signed mean/median absolute/p90 absolute error for SEMF and train mean. Compare split counts exactly and every floating aggregate with absolute tolerance `1e-8 MeV`. Pass only if all match. This is a second implementation in the same machine/runtime, not a second institution or environment. Input and output have already been exposed by the original E02 test; this is replication, not a new holdout evaluation.
