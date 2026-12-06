#!/usr/bin/env python3
"""Materialize identity-only I018/I019 R01 S2n stencils locally.

No mass or model numeric fields are accessed or emitted. Outputs go under the ignored
external/reference_data tree and stdout contains only counts and hashes.
"""
import csv
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / "external/reference_data"
FIT_EXPECTED = {
    "FRDM2012": {
        "file": "reconstructed_fit_sets/frdm2012_ame_keys.csv",
        "count": 2149,
        "keys_sha256": "6d88b04066300f8f16c66587ae1553d9fff59e392482a11f39468254a9c352d6",
        "csv_sha256": "6222f99bc5d214f0a804ecc5aa07eea484b519baa030bea49b7f79b494d84efd",
        "table": "model_audits/i003/frdm2012.json",
        "table_sha256": "35e8582edb40e04af16e31c5f71bb7167b0f74ed45fb8d041ec0faf81d0fc8e9",
        "i018_centers": 1,
        "i018_center_hash": "66ce44fd7114f39751948fe4574743708065409515ae6705af541e74f3deac9a",
        "i019_centers": 12,
        "i019_center_hash": "5ce9fd4ee85f1c269322caa09c68cc068bab44a21b3e29f8488c4f98f5e7a5a3",
    },
    "HFB-24": {
        "file": "reconstructed_fit_sets/hfb24_ame_keys.csv",
        "count": 2353,
        "keys_sha256": "0054c11992eb2c755730155ff77907201e936723568a79318cf992b318cb0c6e",
        "csv_sha256": "2fbf7f151b4b06de284dbd8b1fc1d63ef406abffec20bb22dc1efac990a91e06",
        "table": "model_audits/i003/hfb24-dat",
        "table_sha256": "23ced4dcf37a9ba7a06130dce16f9148a17e4591118857c6779e3ff06a76f63e",
        "i018_centers": 0,
        "i018_center_hash": "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
        "i019_centers": 0,
        "i019_center_hash": "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
    },
}
HISTORICAL_RAW = {
    "AME2003": {
        "file": "raw/ame2003/mass.mas03",
        "manifest": "raw/ame2003/mass.mas03.manifest.json",
        "sha256": "33405560376f2adfb190beec44213523ec79149804df94e436d608019a4c70d1",
    },
    "AME2012": {
        "file": "raw/ame2012/mass.mas12",
        "manifest": "raw/ame2012/mass.mas12.manifest.json",
        "sha256": "81e887c71c2c54c76caea36fd861b195a7f3eeb77d04b520e05fa97e0eedd7f3",
    },
}
AME2026_PATH = BASE / "normalized/ame2026.jsonl"
AME2026_SHA256 = "1071b7a4eebf07f82e5f260fbd1e4f7bce7df4756c27770d70af184d16ac6acf"
OUTPUT_DIR = BASE / "reconstructed_fit_sets/r01_full_stencils"


def sha256(data):
    return hashlib.sha256(data).hexdigest()


def key_hash(keys):
    content = "".join(f"{z},{n},{a}\n" for z, n, a in sorted(keys)).encode("ascii")
    return sha256(content)


def read_fit_keys(path, expected):
    raw = path.read_bytes()
    assert sha256(raw) == expected["csv_sha256"], f"fit-key CSV hash mismatch: {path.name}"
    with path.open(newline="", encoding="ascii") as f:
        rows = list(csv.DictReader(f))
    keys = {(int(r["Z"]), int(r["N"]), int(r["A"])) for r in rows}
    assert len(rows) == expected["count"] == len(keys), f"fit-key count/duplicates mismatch: {path.name}"
    assert key_hash(keys) == expected["keys_sha256"], f"fit-key identity hash mismatch: {path.name}"
    return keys, raw


def read_model_keys(path, model):
    raw = path.read_bytes()
    expected_hash = FIT_EXPECTED[model]["table_sha256"]
    assert sha256(raw) == expected_hash, f"model-table hash mismatch: {path.name}"
    if model == "FRDM2012":
        table = json.loads(raw)
        keys = {(int(row[0]), int(row[1]), int(row[0]) + int(row[1])) for row in table["rows"]}
    else:
        keys = set()
        for line in raw.decode("ascii", errors="replace").splitlines()[3:]:
            fields = line.split()
            if len(fields) < 2:
                continue
            try:
                z, a = int(fields[0]), int(fields[1])
            except ValueError:
                continue
            keys.add((z, a - z, a))
    return keys, raw


def read_current():
    raw = AME2026_PATH.read_bytes()
    assert sha256(raw) == AME2026_SHA256, "normalized AME2026 hash mismatch"
    by_key = {}
    for line in raw.splitlines():
        r = json.loads(line)
        key = (int(r["Z"]), int(r["N"]), int(r["A"]))
        by_key[key] = {
            "Z": key[0],
            "N": key[1],
            "A": key[2],
            "mass_status": r["mass_excess_source_status"],
            "numeric_status": r["mass_excess_keV"]["status"],
        }
    return by_key, raw


def verify_historical_inputs():
    results = {}
    for edition, cfg in HISTORICAL_RAW.items():
        raw = (BASE / cfg["file"]).read_bytes()
        manifest_bytes = (BASE / cfg["manifest"]).read_bytes()
        manifest = json.loads(manifest_bytes)
        assert sha256(raw) == cfg["sha256"] == manifest["sha256"], f"{edition} source hash mismatch"
        assert manifest["edition"] == edition, f"{edition} manifest edition mismatch"
        results[edition] = {"sha256": sha256(raw), "bytes": len(raw), "manifest_sha256": sha256(manifest_bytes)}
    return results


def valid_ame_record(record):
    return record is not None and record["mass_status"] == "unmarked_evaluated" and record["numeric_status"] == "numeric"


def stencil_for(center, current):
    z, n, a = center
    keys = [(z, n, a), (z, n - 1, a - 1), (z, n - 2, a - 2)]
    if all(valid_ame_record(current.get(k)) for k in keys):
        return keys
    return None


def make_record(model, criterion, center, members, model_keys=None):
    row = {"model": model, "criterion": criterion, "center": list(center), "members": [list(k) for k in members]}
    if model_keys is not None:
        row["model_prediction_key_present"] = [k in model_keys for k in members]
    row["ame_status"] = ["unmarked_evaluated_numeric"] * 3
    return json.dumps(row, separators=(",", ":"), sort_keys=True).encode("ascii") + b"\n"


def in_radius_one_ring(key, training_zn):
    z, n, _ = key
    for tz, tn in training_zn:
        if (tz, tn) == (z, n):
            continue
        if max(abs(tz - z), abs(tn - n)) <= 1:
            return True
    return False


def write_records(path, records):
    path.parent.mkdir(parents=True, exist_ok=True)
    raw = b"".join(records)
    path.write_bytes(raw)
    return {"path": str(path.relative_to(ROOT)), "records": len(records), "sha256": sha256(raw)}


def main():
    current, ame_raw = read_current()
    output = {
        "historical_raw_inputs": verify_historical_inputs(),
        "AME2026_normalized_sha256": sha256(ame_raw),
        "models": {},
    }
    for model, cfg in FIT_EXPECTED.items():
        fit_keys, fit_raw = read_fit_keys(BASE / cfg["file"], cfg)
        model_keys, table_raw = read_model_keys(BASE / cfg["table"], model)
        training_zn = {(z, n) for z, n, _ in fit_keys}
        training_a = {a for _, _, a in fit_keys}
        eligible_centers = []
        for key, record in current.items():
            z, n, a = key
            if z < 8 or n < 8 or not valid_ame_record(record):
                continue
            eligible_centers.append(key)

        primary_records = []
        strict_records = []
        sensitivity_records = []
        primary_centers = set()
        sensitivity_centers = set()
        for center in sorted(eligible_centers):
            members = stencil_for(center, current)
            if members is None:
                continue
            i018_center_eligible = (
                center not in fit_keys
                and (center[0], center[1]) not in training_zn
                and all(abs(center[2] - ta) > 2 for ta in training_a)
            )
            if i018_center_eligible:
                primary_centers.add(center)
                primary_records.append(make_record(model, "I018_center_A2", center, members, model_keys))

                member_fit_disjoint = all(k not in fit_keys for k in members)
                member_a_embargo = all(all(abs(k[2] - ta) > 2 for ta in training_a) for k in members)
                if member_fit_disjoint and member_a_embargo:
                    strict_records.append(make_record(model, "I018_stencil_member_A2_diagnostic", center, members, model_keys))

            i019 = (
                all(k not in fit_keys and (k[0], k[1]) not in training_zn for k in members)
                and all(not in_radius_one_ring(k, training_zn) for k in members)
                and all(k in model_keys for k in members)
            )
            if i019:
                sensitivity_centers.add(center)
                sensitivity_records.append(make_record(model, "I019_stencil_member_ring1", center, members, model_keys))

        primary_center_hash = key_hash(primary_centers)
        sensitivity_center_hash = key_hash(sensitivity_centers)
        assert len(primary_centers) == cfg["i018_centers"], f"I018 count drift for {model}"
        assert len(sensitivity_centers) == cfg["i019_centers"], f"I019 count drift for {model}"

        files = {
            "i018_primary_full_stencils": write_records(OUTPUT_DIR / f"{model.lower().replace('-', '')}_i018_A2_full_stencils.jsonl", primary_records),
            "i018_stencil_member_A2_diagnostic": write_records(OUTPUT_DIR / f"{model.lower().replace('-', '')}_i018_A2_stencil_member_diagnostic.jsonl", strict_records),
            "i019_ring1_full_stencils": write_records(OUTPUT_DIR / f"{model.lower().replace('-', '')}_i019_ring1_full_stencils.jsonl", sensitivity_records),
        }
        output["models"][model] = {
            "fit_candidate_count": len(fit_keys),
            "fit_candidate_keys_sha256": cfg["keys_sha256"],
            "fit_candidate_csv_sha256": sha256(fit_raw),
            "model_table_sha256": sha256(table_raw),
            "model_table_key_count": len(model_keys),
            "i018_primary_center_count": len(primary_centers),
            "i018_primary_center_keys_sha256": primary_center_hash,
            "i018_legacy_center_hash_match": primary_center_hash == cfg["i018_center_hash"],
            "i018_primary_stencil_member_A2_disjoint_count": len(strict_records),
            "i018_primary_centers_with_all_three_model_prediction_keys": sum(
                all(k in model_keys for k in stencil_for(center, current)) for center in primary_centers
            ),
            "i018_stencil_member_A2_diagnostic_sha256": files["i018_stencil_member_A2_diagnostic"]["sha256"],
            "i019_ring1_center_count": len(sensitivity_centers),
            "i019_ring1_center_keys_sha256": sensitivity_center_hash,
            "i019_legacy_center_hash_match": sensitivity_center_hash == cfg["i019_center_hash"],
            "i018_primary_full_stencils_file": files["i018_primary_full_stencils"],
            "i018_stencil_member_A2_file": files["i018_stencil_member_A2_diagnostic"],
            "i019_ring1_full_stencils_file": files["i019_ring1_full_stencils"],
        }
    print(json.dumps(output, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
