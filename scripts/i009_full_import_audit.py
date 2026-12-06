#!/usr/bin/env python3
"""Full-file AME2026/NUBASE2026 integrity and status audit; no physics score."""
import collections
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / "external/reference_data"
SPECS = {
    "AME2026": ("ame2026/mass.mas26", "ame2026.jsonl"),
    "NUBASE2026": ("nubase2026/nubase.mas26", "nubase2026.jsonl"),
}


def audit(name, raw_rel, norm_rel):
    raw = BASE / "raw" / raw_rel
    norm = BASE / "normalized" / norm_rel
    manifest = json.loads(raw.with_suffix(raw.suffix + ".manifest.json").read_text())
    raw_bytes = raw.read_bytes()
    digest = hashlib.sha256(raw_bytes).hexdigest()
    assert digest == manifest["sha256"], name + " raw hash mismatch"
    lines = raw_bytes.decode("utf-8").splitlines()
    seen, counts = set(), collections.Counter()
    z_values, a_values = [], []
    for number, line in enumerate(norm.read_text().splitlines(), 1):
        row = json.loads(line)
        source = row["source_line"]
        assert 1 <= source <= len(lines) and lines[source - 1] == row["raw_line"], (name, number, source)
        key = (row["Z"], row["N"]) if name == "AME2026" else (row["A"], row["Z"], row["state_code"], row["state_symbol"])
        assert key not in seen, (name, "duplicate", key)
        seen.add(key)
        assert row["Z"] >= 0 and row["A"] >= 1, (name, key)
        if name == "AME2026":
            assert row["A"] == row["Z"] + row["N"] and row["nz"] == row["N"] - row["Z"], key
        else:
            assert row["A"] >= row["Z"], key
        source_status = row["mass_excess_keV"]["status"]
        expected_status = {
            "estimated": "estimated_marker", "numeric": "unmarked_evaluated",
            "blank": "missing", "not_calculable": "not_calculable", "invalid": "invalid",
        }[source_status]
        assert row["mass_excess_source_status"] == expected_status, (name, key, source_status)
        z_values.append(row["Z"])
        a_values.append(row["A"])
        counts["mass_source:" + row["mass_excess_source_status"]] += 1
        for field, value in row.items():
            if isinstance(value, dict) and "status" in value:
                counts[field + ":" + value["status"]] += 1
                if value["status"] == "numeric":
                    assert isinstance(value["value"], (float, int)), (name, key, field)
        counts["records"] += 1
    assert counts["records"] == (3723 if name == "AME2026" else 6151), name
    return {"raw_sha256": digest, "normalized_sha256": hashlib.sha256(norm.read_bytes()).hexdigest(),
            "raw_lines": len(lines), "records": counts["records"], "unique_keys": len(seen),
            "Z_min_max": [min(z_values), max(z_values)], "A_min_max": [min(a_values), max(a_values)],
            "status_counts": dict(sorted(counts.items()))}


if __name__ == "__main__":
    print(json.dumps({name: audit(name, *paths) for name, paths in SPECS.items()}, indent=2, sort_keys=True))
