#!/usr/bin/env python3
"""I040 aggregate mirror-overlap masks for the frozen I006 model atlas.

All three preregistered source hashes are verified before CSV parsing. Only
aggregate results are written, under ignored research/outputs/i040/.
"""
import csv
import hashlib
import json
from collections import Counter
from decimal import Decimal
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ATLAS = ROOT / "research/outputs/i006/pointwise_atlas.csv"
SOURCES = {
    "atlas": (ATLAS, "1c04c5bf68faaa51d25a164a362e786cbcd931da35964f66d78cdb51847ec344"),
    "FRDM2012": (ROOT / "external/reference_data/model_audits/i003/frdm2012.json",
                 "35e8582edb40e04af16e31c5f71bb7167b0f74ed45fb8d041ec0faf81d0fc8e9"),
    "HFB24": (ROOT / "external/reference_data/model_audits/i003/hfb24-dat",
              "23ced4dcf37a9ba7a06130dce16f9148a17e4591118857c6779e3ff06a76f63e"),
}
MASKS = {
    "M2": ("S2n", "S2p"),
    "M1": ("S1n", "S1p"),
    "M_all": ("S1n", "S1p", "S2n", "S2p"),
}
MODEL_PREFIX = {"FRDM2012": "FRDM", "HFB24": "HFB24"}
EDGE_FIELD = {"FRDM2012": "FRDM2012_table_edge_distance",
              "HFB24": "HFB-24_table_edge_distance"}
OUT = ROOT / "research/outputs/i040/mirror_mask_aggregates.json"


def sha256(path):
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def load_atlas():
    verified = {}
    for name, (path, expected) in SOURCES.items():
        actual = sha256(path)
        if actual != expected:
            raise SystemExit(f"STOP: {name} hash mismatch; expected={expected}; actual={actual}")
        verified[name] = actual

    records = {}
    with ATLAS.open(newline="", encoding="utf-8") as stream:
        reader = csv.DictReader(stream)
        required = {"Z", "N", "A", *EDGE_FIELD.values()}
        for prefix in MODEL_PREFIX.values():
            required.update(f"{prefix}_{name}_keV" for mask in MASKS.values() for name in mask)
        if reader.fieldnames is None or not required.issubset(reader.fieldnames):
            raise SystemExit("STOP: one or more preregistered fields are missing")
        for row in reader:
            key = (int(row["Z"]), int(row["N"]))
            if key in records or int(row["A"]) != key[0] + key[1]:
                raise SystemExit("STOP: duplicate key or inconsistent A=Z+N")
            records[key] = row
    return verified, records


def val(row, prefix, observable):
    raw = row[f"{prefix}_{observable}_keV"]
    return None if raw == "" else Decimal(raw)


def edge_distance(row, model):
    raw = row[EDGE_FIELD[model]]
    if raw == "":
        raise SystemExit(f"STOP: missing edge-distance field for {model}")
    return int(raw)


def jaccard(positive, keys):
    subset = positive & keys
    reflected = {(n, z) for z, n in subset}
    union = subset | reflected
    intersection = subset & reflected
    den = len(union)
    if den == 0:
        return {"positive_n": len(subset), "numerator": 0,
                "denominator": 0, "jaccard": None, "eta": None}
    value = Decimal(len(intersection)) / Decimal(den)
    return {"positive_n": len(subset), "numerator": len(intersection),
            "denominator": den, "jaccard": float(value),
            "eta": float(Decimal(1) - value)}


def summarize(model, mask, observables, rows):
    prefix = MODEL_PREFIX[model]
    domain = set(rows)
    support, exclusions = set(), Counter()
    for key in domain:
        mirror = (key[1], key[0])
        if mirror not in domain:
            exclusions["mirror_key_absent"] += 1
            continue
        center_values = [val(rows[key], prefix, name) for name in observables]
        if any(value is None for value in center_values):
            exclusions["required_stencil_missing_at_key"] += 1
            continue
        reflected_values = [val(rows[mirror], prefix, name) for name in observables]
        if any(value is None for value in reflected_values):
            exclusions["required_stencil_missing_at_mirror"] += 1
            continue
        support.add(key)
    if {(n, z) for z, n in support} != support:
        raise SystemExit("STOP: constructed mirror support is not symmetric")

    positive = {
        key for key in support
        if all(val(rows[key], prefix, name) > 0 for name in observables)
    }
    edge_bins = Counter()
    interior = set()
    for key in support:
        d_center = edge_distance(rows[key], model)
        d_mirror = edge_distance(rows[(key[1], key[0])], model)
        edge_bins["0" if d_center == 0 else "1" if d_center == 1 else "2_plus"] += 1
        if d_center >= 2 and d_mirror >= 2:
            interior.add(key)

    return {
        "model": model,
        "mask": mask,
        "required_observables": list(observables),
        "common_domain_n": len(domain),
        "mirror_complete_support_n": len(support),
        "support_exclusions": dict(sorted(exclusions.items())),
        "edge_distance_bins_on_support": {name: edge_bins[name] for name in ("0", "1", "2_plus")},
        "all_support": jaccard(positive, support),
        "both_keys_at_least_two_cells_from_model_table_edge": {
            "support_n": len(interior), **jaccard(positive, interior)
        },
    }


def main():
    verified, rows = load_atlas()
    metrics = [summarize(model, name, observables, rows)
               for model in MODEL_PREFIX for name, observables in MASKS.items()]
    payload = {
        "iteration": "I040",
        "scope": "descriptive published-model mask overlap; no truth or uncertainty inference",
        "input_hashes": verified,
        "common_domain_n": len(rows),
        "metrics": metrics,
    }
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps({"status": "completed", "aggregate_output": str(OUT.relative_to(ROOT)),
                      "output_sha256": sha256(OUT), "input_hashes": verified,
                      "common_domain_n": len(rows), "metrics": metrics}, sort_keys=True))


if __name__ == "__main__":
    main()
