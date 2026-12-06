#!/usr/bin/env python3
"""Report R01 key coverage and verify the R02 freeze without scoring."""
import hashlib
import itertools
import json
import sqlite3
from collections import Counter, defaultdict
from pathlib import Path

from parse_ame import parse_line

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "external/reference_data"
FROZEN = DATA / "splits/r01r02_v1"


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def jsonl(path):
    with path.open() as handle:
        return [json.loads(line) for line in handle]


def historical_keys(path):
    with path.open() as handle:
        rows = (parse_line(line, i) for i, line in enumerate(handle, 1))
        return {(r["Z"], r["N"]) for r in rows if r and
                r["mass_excess_keV"]["status"] == "numeric"}


def stencil(key, step):
    z, n = key
    return {key, (z-step, n), (z, n-step)}


def code(key):
    z, n = key
    return (z+n)*10000 + z*10


def main():
    manifest_path = FROZEN / "frozen_manifest.json"
    hashes = {"frozen_manifest": digest(manifest_path)}
    if hashes["frozen_manifest"] != "b1e2c82b45aaf3b0271dd0682e274176709d621d6537dc069ecd59abcd1a837e":
        raise SystemExit("Frozen manifest differs from I003")
    manifest = json.loads(manifest_path.read_text())
    for item in [*manifest["inputs"].values(), manifest["assignment_file"], manifest["pair_candidate_file"]]:
        if digest(ROOT / item["path"]) != item["sha256"]:
            raise SystemExit(f'Frozen input differs: {item["path"]}')
    amendment = ROOT / "research/preregistrations/R01_R02_symmetry_v1.0.1.md"
    if digest(amendment) != "b12f547c307ecad7ec93fc3e6f487ebf14fd0897419e93a39ae10c8666ebff25":
        raise SystemExit("Frozen amendment differs from I003")
    assignments = jsonl(FROZEN / "nuclide_assignments.jsonl")
    lookup = {(r["Z"], r["N"]): r for r in assignments}
    pairs = [p for p in jsonl(FROZEN / "mirror_pair_candidates.jsonl")
             if p["scoring_eligible_after_embargo"]]
    counts = Counter(p["split"] for p in pairs)
    if counts != {"calibration": 10, "validation": 1, "test": 6} or len({p["pair_id"] for p in pairs}) != 17:
        raise SystemExit("Unexpected frozen pair inventory")
    for pair in pairs:
        for member in [pair["first"], pair["mirror"]]:
            row = lookup[member["Z"], member["N"]]
            if row["embargoed"] or (row["A_block"], row["split"]) != (pair["A_block"], pair["split"]):
                raise SystemExit(f'Assignment mismatch: {pair["pair_id"]}')

    models = DATA / "model_audits/i003"
    frdm = models / "frdm2012.json"
    hfb = models / "hfb24-dat"
    ame03 = DATA / "raw/ame2003/mass.mas03"
    ame12 = DATA / "raw/ame2012/mass.mas12"
    for path in [frdm, hfb, ame03, ame12, models / "ptag191_arxiv.pdf", models / "isb_interaction.zip"]:
        hashes[str(path.relative_to(ROOT))] = digest(path)
    frdm_keys = {(r[0], r[1]) for r in json.loads(frdm.read_text())["rows"]}
    hfb_keys = {(int(z), int(a)-int(z)) for line in hfb.read_text().splitlines()[3:]
                if line.strip() for z, a in [line.split()[:2]]}
    historical = historical_keys(ame03) | historical_keys(ame12)

    results = defaultdict(Counter)
    database = DATA / "normalized/ame2026_covariance.sqlite3"
    with sqlite3.connect(database.as_uri() + "?mode=ro", uri=True) as db:
        for split in counts:
            evaluated = {key for key, row in lookup.items() if row["split"] == split
                         and not row["embargoed"] and row["mass_excess_source_status"] == "unmarked_evaluated"}
            common = evaluated & frdm_keys & hfb_keys
            screened = common - historical
            complete = {key for key in common if stencil(key, 2) <= common}
            for key in sorted(evaluated):
                row = lookup[key]
                block = results[f'{split}/{row["A_block"]}']
                block["evaluated"] += 1
                if key not in common:
                    block["outside_common_tables"] += 1
                    continue
                block["common_parents"] += 1
                block["historically_screened_parents"] += key in screened
                if key not in complete:
                    block["missing_two_particle_stencil"] += 1
                    continue
                block["complete"] += 1
                mirrored = key[::-1]
                block["missing_reflected_stencil"] += mirrored not in complete
                if mirrored not in complete:
                    continue
                block["reflected_complete"] += 1
                deps = stencil(key, 2) | stencil(mirrored, 2)
                codes = sorted(map(code, deps | {(0, 1), (1, 0)}))
                available = all(db.execute(
                    "SELECT 1 FROM covariance WHERE nuclide_code_1=? AND nuclide_code_2=?",
                    (high, low)).fetchone() for low, high in itertools.combinations_with_replacement(codes, 2))
                block["missing_full_joint_covariance"] += not available
                block["both_stencils_pass_historical_screen"] += deps <= screened
                block["joint_covariance_and_historical_screen"] += available and deps <= screened
            for key in common:
                results[f'{split}/{lookup[key]["A_block"]}']["complete_after_historical_screen"] += stencil(key, 2) <= screened
    test = sum((c for name, c in results.items() if name.startswith("test/")), Counter())
    actual = [test[k] for k in ("common_parents", "complete", "historically_screened_parents", "complete_after_historical_screen")]
    if actual != [130, 57, 16, 0]:
        raise SystemExit(f"Unexpected R01 counts: {actual}")
    print(json.dumps({"sha256": hashes, "r01_by_split_and_block": dict(results), "r01_test": {**dict(test), "complete_after_historical_screen": test["complete_after_historical_screen"], "joint_covariance_and_historical_screen": test["joint_covariance_and_historical_screen"]},
                      "r02_splits": counts, "r02_test": [p["pair_id"] for p in pairs if p["split"] == "test"]},
                     indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
