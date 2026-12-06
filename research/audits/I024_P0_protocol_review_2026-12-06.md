# I024 / P0 protocol review — frozen procedure

Reviewer procedure frozen before code/hash checks (2026-12-06 UTC):

1. Read only the preregistrations, freeze/audit source, I004 manifest schema, and I014 decision. Hash the preregistered artifacts before inspecting their contents.
2. Read frozen I004 artifacts only through SHA-256 and manifest-declared hashes; never open their records or execute code that prints identities.
3. Exercise split semantics using a new synthetic fixture in `/tmp`: deterministic A-block assignment, both mirror members inheriting the same block, and ±2 A embargo around a split transition. Do not copy any project keys.
4. Review lineage, leakage controls and conditional gates in source text. Record open issues without calculating physical quantities or scoring.
5. P0 is open if hashes, synthetic semantics, or no-leakage claims cannot be established within scope. This review itself does not award validation progress.

This procedure is fixed before checks. No frozen identities, labels, values, scores or outcomes will be read or printed.

## Review results

### Frozen source and integrity checks

Recorded hashes match the preregistration:

| Artifact | SHA-256 | Result |
|---|---|---|
| `R01_R02_symmetry_v1.md` | `bd61eae7408e74c2ffa10afd909d605105c5bbaea79546eca9835de62fd61d6d` | match |
| `R01_R02_symmetry_v1.0.1.md` | `b12f547c307ecad7ec93fc3e6f487ebf14fd0897419e93a39ae10c8666ebff25` | match |
| `freeze_symmetry_dataset.py` | `1662b11db531791f4dd30a3805276882b46385579a99a11113eaffde64b0ab74` | match |
| `audit_i004.py` | `5ec02945cea114e0070e71a41337558325a76e1bd45199c2724985a7e5883926` | match |
| Frozen manifest | `b1e2c82b45aaf3b0271dd0682e274176709d621d6537dc069ecd59abcd1a837e` | match |
| Assignment artifact | `a20d4c2da89cc1ac0e77e72b2469c11fc59a421f439cefa3bc31cf69a4278b2f` | match |
| Pair-candidate artifact | `aa4d077a5ec33131feae765216b35e38f5806c5dec9462793be73566637cd793` | match |

The assignment and candidate artifact hashes were compared with the manifest declarations without opening the files. No output-producing I004 audit or scoring code was run.

### Synthetic split and embargo fixture

Command: inline Python 3 standard-library fixture using SHA-256 block assignment rule from the preregistration, 230 synthetic `(A,Z,N)` rows constructed with explicit mirror pairs, and two independent executions of the assignment routine. Result: deterministic outputs; mirror members always share block/split; same-A rows share assignment; embargo indicator exactly matches `any(abs(A-boundary)<=2)` at split transitions. Synthetic transition boundaries were A=10 and A=30.

This verifies the declared arithmetic and intended semantics against a synthetic fixture. It does not execute the project freezer, inspect actual frozen assignments, or prove that every possible implementation path is correct.

### Protocol and implementation review

The preregistration assigns every same-A row to the same `A//10` block, then assigns blocks deterministically from the frozen hash seed. The implementation uses this block assignment for isobars; mirror lookup fixes A and swaps Z,N, so mirror partners inherit the same block/split. Embargo boundaries arise only where adjacent block labels differ and rows are embargoed when `abs(A-boundary)<=2`. Candidate scoring eligibility requires both scientific eligibility reasons to be absent and the shared assignment not embargoed.

The protocol separates AME/NUBASE descriptive evaluations from external model predictions and explicitly warns that global evaluation inputs and common mass-model lineage prevent the split from being independent validation. Model provenance, exact fit membership, calibration data, and complete post-fit prediction stencils remain required before scoring. The preregistered ±2 A policy addresses local stencil leakage; it cannot establish independence from shared experimental inputs, evaluation models, or unknown training membership.

I014 and its later reassessment keep the predictive gate closed: I018 provides rule-derived candidate membership with count agreement but not direct author confirmation, and the available common post-fit stencil coverage fails the documented minimum. Later I019–I022 alternatives also fail their stated lineage/coverage/output gates. Therefore no predictive protocol v2, calibration, solver, or score is authorized by the reviewed state.

No direct A-block or ±2 A stencil leakage defect was identified in the reviewed split logic. Residual limitations are explicit: model fit lineage and shared evaluation dependencies remain unresolved; the synthetic fixture cannot validate actual frozen assignment contents; and the very limited empirical coverage is not resolved by protocol integrity.

## Decision

**I024 protocol-review gate: PASS, with stated limitations.** Its acceptance rule is limited to (a) matching protocol and frozen artifact hashes, (b) passing the synthetic split/embargo checks, and (c) finding no unaddressed code defect in the narrow claims about direct A-block and adjacent-stencil leakage. All three conditions passed in this review. The acceptance rule explicitly treats shared evaluation inputs, unconfirmed model fit lineage, and narrow empirical coverage as limitations, not as failures of this protocol-review gate. No specific I024 acceptance criterion failed.

**R01 predictive eligibility remains CLOSED/FAIL under I014.** This is a separate downstream gate: model fit lineage and common post-fit stencil coverage remain insufficient for independent predictive scoring. I024 passing the protocol review does not satisfy those R01 prerequisites, authorize calibration or scoring, establish scientific validation, or increase validation progress. The frozen membership itself was not inspected, consistent with the no-identity rule; its integrity was checked by hash only.

## Reproduction

1. Recompute the seven hashes listed above with `sha256sum`.
2. Verify only manifest-declared assignment and candidate hashes using file hashing; do not parse either JSONL.
3. Re-run the inline synthetic fixture described above with a fresh in-memory fixture.
4. Review `split_for_block`, adjacent-block boundary construction, `embargo_boundaries`, mirror lookup, and the I014 gate text. Do not execute `audit_i004.py`.
