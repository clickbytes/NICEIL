# I024 preregistration — independent P0 protocol review

Date: 2026-12-06 UTC. Research threads R14/R01/R02. Hypotheses H00/H01/H02.

## Objective

Complete the broader P0 independent source/protocol review required by `NICEIL_MASTER_RESEARCH.md` after the I012 import review. Review the frozen R01/R02 protocol and its implementation for lineage, leakage controls, integrity checks, and scope limitations. This is a protocol audit, not a physical analysis.

## Frozen review inputs

| Artifact | SHA-256 |
|---|---|
| `research/preregistrations/R01_R02_symmetry_v1.md` | `bd61eae7408e74c2ffa10afd909d605105c5bbaea79546eca9835de62fd61d6d` |
| `research/preregistrations/R01_R02_symmetry_v1.0.1.md` | `b12f547c307ecad7ec93fc3e6f487ebf14fd0897419e93a39ae10c8666ebff25` |
| `scripts/freeze_symmetry_dataset.py` | `1662b11db531791f4dd30a3805276882b46385579a99a11113eaffde64b0ab74` |
| `scripts/audit_i004.py` | `5ec02945cea114e0070e71a41337558325a76e1bd45199c2724985a7e5883926` |
| I004 frozen manifest | `b1e2c82b45aaf3b0271dd0682e274176709d621d6537dc069ecd59abcd1a837e` |
| I004 assignment file | `a20d4c2da89cc1ac0e77e72b2469c11fc59a421f439cefa3bc31cf69a4278b2f` |
| I004 pair-candidate file | `aa4d077a5ec33131feae765216b35e38f5806c5dec9462793be73566637cd793` |

## Predeclared checks

1. Independently inspect the base and amended R01/R02 preregistrations, the freeze implementation, its I004 manifest format, and the protocol audit code. Record hashes before review.
2. Verify by hash only that frozen I004 artifacts match the manifest's recorded values. Do not print or inspect frozen holdout identities, labels, mass values, scores, or outcomes; do not invoke code that emits them.
3. Use a fresh temporary synthetic fixture (not project data) to check deterministic A-block grouping, mirror-partner co-location, and the declared neighboring-A embargo behavior. State clearly what properties this fixture does and does not prove.
4. Review whether protocol and code distinguish descriptive AME evaluation from independent prediction; identify unstated assumptions, leakage paths, and conditional gates. Check the I014 decision against the documented model-lineage/stencil prerequisites without opening keys or outcomes.
5. Run only non-scoring code/integrity checks that cannot expose frozen test identities. Do not run a solver or calibration and do not read values/scores from the frozen test.

## Acceptance rule

P0 may pass only if (a) protocol hashes and frozen artifact hashes reconcile, (b) the declared split/embargo logic passes synthetic checks, and (c) no unaddressed code defect invalidates the narrow claims of no direct A-block or adjacent-stencil leakage. Shared evaluation inputs, unconfirmed model fit lineage, and the narrow empirical coverage remain explicit limitations. Any failure or unverifiable condition leaves P0 open.

## Stop rules

Do not inspect holdout IDs or outcomes. Do not modify preregistrations, code, frozen files, or model data. Do not broaden eligibility or tune a split. If a necessary check would require accessing holdout values/identities, report it as unverified rather than proceeding.

## Planned artifact

An independent reviewer will preregister their procedure before checks and produce a dated report with source hashes, commands, synthetic fixture, discrepancies, limitations and a pass/open decision. No author contact or solver is authorized.
