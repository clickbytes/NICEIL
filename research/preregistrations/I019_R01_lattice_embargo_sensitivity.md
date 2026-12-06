# I019 preregistration — 2026-12-07 UTC

## Purpose and limitation

After I018's preregistered ±2 A embargo left no common model stencil, quantify a separately defined grid-local leakage sensitivity. This is post hoc relative to I018 and cannot replace its primary conservative result or unlock a predictive claim. It is an aggregate feasibility check only; no scores, energies, key lists, or frozen test membership are opened.

## Fixed rule

Use the previously reconstructed, rule-derived AME2003/AME2012 fit sets. For each AME2026 unmarked parent center `(Z,N)`, the S2n mass stencil is `[(Z,N),(Z,N-1),(Z,N-2)]`. Keep a center only if each stencil key is not a training key and no training key lies in the Chebyshev-radius-1 ring around any stencil member; a ring cell is `(Z+dz,N+dn)` for `dz,dn ∈ {-1,0,1}`, excluding `(0,0)`. Treat negative coordinates as outside the lattice. Require all three center/daughter records present and numeric unmarked in AME2026 and all model predictions present in both model tables. Report per-model and common counts, plus key-set hashes only. No AME outcomes, separation-energy values, residuals, score metrics, or holdout assignment labels may be read.

## Interpretation and stop rule

This fixed physical-coordinate buffer tests immediate-neighbor contamination only; it is not equivalent to I018's ±2 A embargo and is not guaranteed to remove shared AME evaluation dependence or unrecorded training inputs. It cannot be selected as primary based on its resulting coverage. If common support remains insufficient, record negative feasibility and stop this model pair. Any later predictive endpoint/split requires a new preregistration committed before calculations and independent review.
