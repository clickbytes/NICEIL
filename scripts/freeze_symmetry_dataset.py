#!/usr/bin/env python3
"""Freeze R01/R02 key assignments without calculating physical endpoints."""
import hashlib
import json
import math
import sqlite3
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / "external" / "reference_data"
PREREG = ROOT / "research" / "preregistrations" / "R01_R02_symmetry_v1.md"
OUT = BASE / "splits" / "r01r02_v1"


def sha256_bytes(value):
    return hashlib.sha256(value).hexdigest()


def sha256_file(path):
    return sha256_bytes(path.read_bytes())


def load_jsonl(path):
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines()]


def split_for_block(block):
    seed_text = f"NICEIL-R01R02-v1|Ablock={block}"
    digest = hashlib.sha256(seed_text.encode("ascii")).hexdigest()
    slot = int(digest[:16], 16) % 10
    name = "calibration" if slot <= 5 else "validation" if slot <= 7 else "test"
    return {"block": block, "seed_text": seed_text, "sha256": digest,
            "slot": slot, "split": name}


def field_is_finite_numeric(value):
    return (isinstance(value, dict) and value.get("status") == "numeric"
            and isinstance(value.get("value"), (int, float))
            and math.isfinite(value["value"]))


def normalized_spin(row):
    raw = (row.get("spin_parity_isospin") or "").strip()
    normalized = raw[:-1].rstrip() if raw.endswith("*") else raw
    uncertain = (not normalized or "#" in normalized or "?" in normalized
                 or "(" in normalized or ")" in normalized)
    return raw, normalized, uncertain


def atomic_code(row):
    # AME covariance nuclide code, verified against the published A=1/A=3 rows.
    return row["A"] * 10000 + row["Z"] * 10


def main():
    ame_path = BASE / "normalized" / "ame2026.jsonl"
    nubase_path = BASE / "normalized" / "nubase2026.jsonl"
    covariance_path = BASE / "normalized" / "ame2026_covariance.sqlite3"
    assignments_path = OUT / "nuclide_assignments.jsonl"
    pairs_path = OUT / "mirror_pair_candidates.jsonl"
    manifest_path = OUT / "frozen_manifest.json"
    if any(path.exists() for path in (assignments_path, pairs_path, manifest_path)):
        raise SystemExit(f"refusing to overwrite a frozen dataset under {OUT}")
    if not PREREG.exists():
        raise SystemExit(f"missing preregistration: {PREREG}")

    ame = load_jsonl(ame_path)
    nubase = load_jsonl(nubase_path)
    ame_by_zn_a = {(row["Z"], row["N"], row["A"]): row for row in ame}
    if len(ame_by_zn_a) != len(ame):
        raise SystemExit("duplicate AME isotope identity")
    nubase_ground = {}
    for row in nubase:
        if row.get("state_code") == "0" and row.get("state_symbol", "") == "":
            identity = (row["Z"], row["A"])
            if identity in nubase_ground:
                raise SystemExit(f"duplicate NUBASE ground state: {identity}")
            nubase_ground[identity] = row

    min_block = min(row["A"] // 10 for row in ame)
    max_block = max(row["A"] // 10 for row in ame)
    blocks = {block: split_for_block(block) for block in range(min_block, max_block + 1)}
    boundaries = [10 * (block + 1) for block in range(min_block, max_block)
                  if blocks[block]["split"] != blocks[block + 1]["split"]]

    assignments = []
    by_ame_id = {}
    for row in sorted(ame, key=lambda item: (item["A"], item["Z"], item["N"])):
        block = row["A"] // 10
        embargo_boundaries = [boundary for boundary in boundaries
                              if abs(row["A"] - boundary) <= 2]
        assignment = {
            "nuclide_id": f"Z{row['Z']}:N{row['N']}:A{row['A']}:ground",
            "Z": row["Z"], "N": row["N"], "A": row["A"],
            "source_line": row["source_line"],
            "mass_excess_source_status": row["mass_excess_source_status"],
            "A_block": block,
            "split": blocks[block]["split"],
            "embargoed": bool(embargo_boundaries),
            "embargo_boundaries_A": embargo_boundaries,
        }
        assignments.append(assignment)
        by_ame_id[(row["Z"], row["N"], row["A"])] = assignment

    with sqlite3.connect(covariance_path) as covariance:
        def has_covariance(code_a, code_b):
            code_1, code_2 = max(code_a, code_b), min(code_a, code_b)
            return covariance.execute(
                "SELECT 1 FROM covariance WHERE nuclide_code_1=? AND nuclide_code_2=?",
                (code_1, code_2),
            ).fetchone() is not None

        pairs = []
        for row in ame:
            if row["Z"] >= row["N"]:
                continue
            mirror_id = (row["N"], row["Z"], row["A"])
            mirror = ame_by_zn_a.get(mirror_id)
            if mirror is None:
                continue
            first_nubase = nubase_ground.get((row["Z"], row["A"]))
            mirror_nubase = nubase_ground.get((mirror["Z"], mirror["A"]))
            reasons = []
            for label, item in (("first", row), ("mirror", mirror)):
                if item["mass_excess_source_status"] != "unmarked_evaluated":
                    reasons.append(f"{label}_mass_not_unmarked_evaluated")
                if not field_is_finite_numeric(item.get("mass_excess_keV")):
                    reasons.append(f"{label}_mass_excess_missing_or_non_numeric")
                if not field_is_finite_numeric(item.get("mass_excess_unc_keV")):
                    reasons.append(f"{label}_mass_uncertainty_missing_or_non_numeric")
            if first_nubase is None:
                reasons.append("first_NUBASE_ground_state_missing")
            if mirror_nubase is None:
                reasons.append("mirror_NUBASE_ground_state_missing")
            first_spin = normalized_spin(first_nubase) if first_nubase else ("", "", True)
            mirror_spin = normalized_spin(mirror_nubase) if mirror_nubase else ("", "", True)
            if first_spin[2]:
                reasons.append("first_spin_or_isospin_not_exact_known")
            if mirror_spin[2]:
                reasons.append("mirror_spin_or_isospin_not_exact_known")
            if not first_spin[2] and not mirror_spin[2] and first_spin[1] != mirror_spin[1]:
                reasons.append("spin_parity_isospin_mismatch")
            covariance_codes = [atomic_code(row), atomic_code(mirror)]
            covariance_present = all(has_covariance(code, code) for code in covariance_codes)
            covariance_present = covariance_present and has_covariance(*covariance_codes)
            if not covariance_present:
                reasons.append("required_AME_covariance_missing")
            assignment = by_ame_id[(row["Z"], row["N"], row["A"])]
            pairs.append({
                "pair_id": f"A{row['A']}:Z{row['Z']}:N{row['N']}|Z{mirror['Z']}:N{mirror['N']}",
                "A": row["A"],
                "first": {"Z": row["Z"], "N": row["N"], "AME_source_line": row["source_line"],
                          "NUBASE_source_line": first_nubase["source_line"] if first_nubase else None,
                          "raw_spin_parity_isospin": first_spin[0],
                          "normalized_spin_parity_isospin": first_spin[1],
                          "mass_excess_source_status": row["mass_excess_source_status"]},
                "mirror": {"Z": mirror["Z"], "N": mirror["N"], "AME_source_line": mirror["source_line"],
                           "NUBASE_source_line": mirror_nubase["source_line"] if mirror_nubase else None,
                           "raw_spin_parity_isospin": mirror_spin[0],
                           "normalized_spin_parity_isospin": mirror_spin[1],
                           "mass_excess_source_status": mirror["mass_excess_source_status"]},
                "A_block": assignment["A_block"],
                "split": assignment["split"],
                "embargoed": assignment["embargoed"],
                "covariance_codes": sorted(covariance_codes, reverse=True),
                "eligible_by_frozen_rules": not reasons,
                "scoring_eligible_after_embargo": not reasons and not assignment["embargoed"],
                "exclusion_reasons": reasons,
            })

    OUT.mkdir(parents=True, exist_ok=True)
    assignments_bytes = ("".join(json.dumps(row, sort_keys=True) + "\n" for row in assignments)).encode("utf-8")
    pairs_bytes = ("".join(json.dumps(row, sort_keys=True) + "\n" for row in pairs)).encode("utf-8")
    assignments_path.write_bytes(assignments_bytes)
    pairs_path.write_bytes(pairs_bytes)
    count_splits = {name: sum(row["split"] == name and not row["embargoed"] for row in assignments)
                    for name in ("calibration", "validation", "test")}
    eligible_pairs = [pair for pair in pairs if pair["scoring_eligible_after_embargo"]]
    pair_counts = {name: sum(pair["scoring_eligible_after_embargo"] and pair["split"] == name
                              for pair in pairs)
                   for name in ("calibration", "validation", "test")}
    inputs = {
        "AME2026_normalized": {"path": str(ame_path.relative_to(ROOT)), "sha256": sha256_file(ame_path)},
        "NUBASE2026_normalized": {"path": str(nubase_path.relative_to(ROOT)), "sha256": sha256_file(nubase_path)},
        "AME2026_covariance_sqlite": {"path": str(covariance_path.relative_to(ROOT)), "sha256": sha256_file(covariance_path)},
        "preregistration": {"path": str(PREREG.relative_to(ROOT)), "sha256": sha256_file(PREREG)},
        "freeze_code": {"path": str(Path(__file__).relative_to(ROOT)), "sha256": sha256_file(Path(__file__))},
    }
    manifest = {
        "dataset_id": "R01-R02-frozen-keys-v1",
        "created_utc": datetime.now(timezone.utc).isoformat(),
        "status": "frozen_keys_only_no_physical_endpoint_or_score_computed",
        "split_rule": "A-block floor(A/10); SHA256 seed NICEIL-R01R02-v1|Ablock=<b>, first 16 hex modulo 10; 0-5 calibration, 6-7 validation, 8-9 test",
        "embargo_rule": "for adjacent A-blocks with differing split labels, embargo all rows with |A - 10*(b+1)| <= 2",
        "block_assignments": [blocks[index] for index in sorted(blocks)],
        "embargo_boundaries_A": boundaries,
        "inputs": inputs,
        "assignment_file": {"path": str(assignments_path.relative_to(ROOT)),
                            "sha256": sha256_bytes(assignments_bytes), "bytes": len(assignments_bytes)},
        "pair_candidate_file": {"path": str(pairs_path.relative_to(ROOT)),
                                 "sha256": sha256_bytes(pairs_bytes), "bytes": len(pairs_bytes)},
        "counts": {
            "AME_ground_state_rows_assigned": len(assignments),
            "rows_by_split_after_embargo": count_splits,
            "mirror_pairs_with_both_AME_rows": len(pairs),
            "mirror_pairs_eligible_before_embargo": sum(pair["eligible_by_frozen_rules"] for pair in pairs),
            "mirror_pairs_excluded_by_frozen_rules": sum(not pair["eligible_by_frozen_rules"] for pair in pairs),
            "eligible_mirror_pairs_after_embargo_by_split": pair_counts,
            "eligible_mirror_pairs_after_embargo_total": len(eligible_pairs),
        },
        "checks": {
            "duplicate_AME_identities": 0,
            "duplicate_NUBASE_ground_states": 0,
            "duplicate_pair_ids": len({pair["pair_id"] for pair in pairs}) != len(pairs),
            "all_mirror_pairs_grouped_by_same_A_block": all(pair["A_block"] == pair["A"] // 10 for pair in pairs),
            "physical_scores_computed": False,
        },
        "limitations": [
            "A-block assignment does not decontaminate AME2026 shared experimental inputs or global evaluation methodology.",
            "Model-level training-data overlap is not resolved by this key freeze; model lineage remains a gate before scoring.",
            "This manifest freezes identities/statuses/splits only; it contains no mirror differences, separation energies, masks, geometry metrics, residuals, or model outcomes.",
        ],
    }
    if manifest["checks"]["duplicate_pair_ids"]:
        raise SystemExit("duplicate mirror pair ID")
    if not manifest["checks"]["all_mirror_pairs_grouped_by_same_A_block"]:
        raise SystemExit("mirror pair crossed A-block assignment")
    manifest_path.write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    manifest["manifest_sha256"] = sha256_file(manifest_path)
    print(json.dumps({
        "status": manifest["status"],
        "manifest": str(manifest_path.relative_to(ROOT)),
        "manifest_sha256": manifest["manifest_sha256"],
        "assigned_rows": len(assignments),
        "mirror_pairs": len(pairs),
        "eligible_pairs_after_embargo": len(eligible_pairs),
        "pair_counts": pair_counts,
    }, sort_keys=True))


if __name__ == "__main__":
    main()
