# NICEIL / M_d pilot report / 2026-12-05

**Iteration:** formal I-0002 could not be opened; this report records the completed subset under E06. No commit hash is available.  
**Research threads:** R01 (methodological setup only), R14.  
**Hypotheses:** H00–H12 remain the project registry; this abstract pilot does not test the physical hypotheses.  
**Question and experiment:** Q-0003 / E06.  
**Goal / test encoded before the first successful run:** Define one explicit M_d family for d=2…12; generate its 2D and 3D projections; measure centroid displacement and covariance isotropy; compare Gaussian controls. The family, sampling, projections and metrics were present in the script before the first run. Analytic expectations and full protocol documentation were written after inspecting initial output, and no numerical pass threshold was specified prospectively. The analysis is therefore exploratory, not a fully preregistered confirmatory test.

## Evidence and versions

- Code: `scripts/md_geometry_pilot.py`, Python 3.13.5, standard library only.
- Seed: 20261205, with deterministic dimension/model/replicate offsets defined in the script.
- Sampling: 5,000 draws × 3 replicates for each of 11 dimensions × 3 variants.
- Models, projections, units and analytic limits: `research/M_D_MODEL.md`. Units are dimensionless.
- Literature seeds: S-0002 (projection evaluation review, extract read) and S-0003 (nuclear-shape review, extract read). This is not a systematic literature review.
- Data files: no external datasets. SHA-256: script `9d6c9959464dc3ddb2b6958d3b87b0a0f1cddb1e76728faab8e88c84021770c7`; metrics `c7ce55a32a3d19139367f7e28ce239e401ec163d4e629f39cf158e9b7117afde`; summary `ac105a94fba8c12946abd0512520b986c4d87b168880da29169711a0a0d35936`; 2D SVG `95f0827d0805661336b7be4690d72499d59b42033594394b4688a4deb15ef8ee`; 3D SVG `9ceb0c9073c4ebe29ccfcf4d02bc0b98afeb0b5bb4c8aa09d160a5e737a3f9f2`.
- Initial pilot execution preceded Git recovery. On 2026-12-05 the missing metadata was recreated as a local Git repository with root commit `workspace-snapshot` (`Recover repository metadata from workspace snapshot`); no prior commits or tags were recoverable. The framework then opened branch `version/0.2`. This reconstructed base is not verified as the original 0.1.0 release.

## Actual actions and commands

- Read the approved plan, `AGENTS.md`, research master brief, data catalog, baseline, legacy extract and log template; inspected the framework's records, ID ledger and release flow.
- Literature search on 2026-12-05 used the source queries recorded in S-0002 and S-0003. Opened an IEEE postprint extract and a CC BY 4.0 review extract. No claim of novelty was assessed.
- `git status --short --branch` failed with “not a git repository”; `.git` was empty and read-only. `python3 tools/release.py --open 0.2 --question Q-0003` failed with `this is not a git checkout`.
- `python scripts/md_geometry_pilot.py ...` could not run because `python` is unavailable in this environment.
- Successful run: `python3 scripts/md_geometry_pilot.py --draws 5000 --replicates 3 --seed 20261205`.
- Output: 477 replicate metric rows; 159 mean/Monte Carlo-SE rows; two SVG projection sheets. The CSVs aggregate three replicate runs; SVGs show 300 points per model/dimension from replicate 1 only.
- `python3 -m py_compile scripts/md_geometry_pilot.py` completed successfully (syntax check; no test suite was added or run).
- `python3 build.py` and `python3 build.py --check` completed successfully: 18 records and 15 framework checks pass; generated README, brief, open questions, TODO, paper and claims index match their records.
- `python3 research.py work` and `python3 research.py stat` confirmed the open data/person tasks and current framework status.

## Results and uncertainty

Full-space covariance anisotropy for the isotropic versus anisotropic controls:

| d | Isotropic \(a\) | Anisotropic \(a\) | Analytic anisotropic \(a_d\) |
|---:|---:|---:|---:|
| 2 | 0.01688 ± 0.00290 | 0.24322 ± 0.00355 | 0.23570 |
| 12 | 0.01269 ± 0.00025 | 0.15443 ± 0.00037 | 0.15331 |

Full-space centroid ratio for the translated control was 0.52336 ± 0.00612 at d=2 and 0.21382 ± 0.00234 at d=12; analytic expectations are 0.53033 and 0.21651. Each ± is the Monte Carlo standard error estimated from only three independent replicates, not a confidence interval for a physical quantity. Results and all dimensions/projections are in `research/outputs/md_geometry_pilot/summary.csv`.

The designed controls separate under these second-moment diagnostics in the finite sample. The anisotropy statistic's magnitude declines with dimension for the chosen eigenvalue sequence because it is normalized by total variance; this is a metric scaling effect, not evidence that the underlying anisotropic Gaussian becomes rotationally invariant. Coordinate and random-frame results must be inspected per projection before interpreting any trend.

## Negative findings, blockers and limits

- The pipeline produces 2D and 3D views, but it does not quantify neighborhood or distance distortion using the projection-quality literature's metrics.
- The model is Gaussian and covariance-level symmetry is built into two controls. There is no dynamical or unconstrained construction from which symmetry could emerge.
- The pilot did not vary grid resolution, sample count, model parameters, or the dimension range. It did not fit named functions, and it has no calibration/validation/test split because no fitting was done.
- Only a seed literature search was completed; primary and competing work still needs review.
- The approved plan's formal framework iteration and branch requirements remain blocked by missing, read-only Git metadata. Therefore this is not a closed version, independent validation, or a physical result.

## Status and next action

**Status:** partial pilot computed; exploratory only. No independent validation. Implementation/validation percentages are not assigned: the master plan's weighted phase gates concern the broader physical research program and do not define weights for this abstract M_d subproject.

**Next concrete action:** after a valid writable Git checkout is available, open `version/0.2` against the released base with `python3 tools/release.py --open 0.2 --question Q-0003`; then open the recorded stability work Q-0004 and complete the projection/function literature review (T-0002) before any function fitting. Q-0005/T-0005 holds the author decision on whether a defensible unforced generator will be defined.

**Reproduction:** from repository root run `python3 scripts/md_geometry_pilot.py --draws 5000 --replicates 3 --seed 20261205`. This overwrites the pilot's CSV/SVG outputs deterministically for the same Python implementation and standard-library PRNG behavior. It performs no external data access and no costly physics solver call.
