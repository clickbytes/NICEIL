# I022 preregistration — AME2016 probabilistic neural mass model screen

Date: 2026-12-06 UTC. Research threads R01/R16; hypotheses H00/H01.

## Candidate and question

Screen Lovell et al., *Nuclear masses learned from a probabilistic neural network* (2022; arXiv:2201.00676; LA-UR-21-27783), identified in the broad R01 literature search. Determine whether its exact training membership, independent evaluation cohort, and row-wise predictions make it a viable independently auditable alternative for R01.

## Predeclared scope and acceptance

Inspect the primary manuscript, appendices/supplements and any linked public artifact. Record dataset edition, row-selection and split rules, whether the released model was fit on the full AME2016 table or only a subset, per-row prediction availability, and model/source hashes and access terms. Candidate advances only if exact membership can be reproduced without guessing, there is an independently defined post-fit cohort with row-level predictions, and the model's target/convention can map to R01's endpoint. Aggregate train/test sizes alone are insufficient. No project split keys, frozen outcomes or local model output tables may be opened; no model training, solver, scoring or coverage calculations in this screen.

## Stopping rules

Stop if membership is random/ambiguous without released identities, if only within-AME random validation is reported, if row-wise predictions are unavailable, if model artifacts are inaccessible or terms are unclear, or if target conventions do not map. Record failure without trying alternate post hoc subsets. Any downstream coverage analysis needs its own preregistration after this screen passes.

## Search provenance

Initial broad search date: 2026-12-06 UTC. Queries included `nuclear mass model "training set" AME2016 2267 fit masses mass table`, `nuclear mass formula "2149" AME2003 "fit" data list supplementary mass predictions`, `global nuclear mass model fitted to AME2012 data release mass table parameter training selection 2353`, and `machine learning nuclear mass model training AME2016 2018 2019 mass table extrapolation data selection`. The focused source inspection begins only after this preregistration.
