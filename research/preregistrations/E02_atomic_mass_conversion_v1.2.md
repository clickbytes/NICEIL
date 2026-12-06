# E02 supplement v1.2 — negative-control clarification

Frozen 2026-12-06 UTC, before any E02 score. The E02 YAML requests shuffling training labels and checking that a predictive score degrades. For the primary predictor the coefficients are fixed and there is no fitted relationship to labels; the required shuffle operation is not defined as written. For a constant baseline, permuting labels leaves the training mean invariant, so it cannot be a meaningful negative control.

Keep the fixed-coefficient SEMF as primary and the train-mean baseline. Do not report a shuffled-label score as evidence. Record this preregistration defect explicitly. A future fitted model may use a permutation control only under a separately frozen protocol. This clarification was made before opening or scoring the test set. It changes no primary endpoint, cohort, split, or metric.
