#!/usr/bin/env python3
"""Independent I012 v2 source-integrity checks; stdlib only, no NICEIL imports."""
import hashlib, json, random, re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SEED = "NICEIL-I012-second-auditor-v2-20261206"

def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def token_status(value):
    value = value.strip()
    if not value: return "blank"
    if "#" in value: return "estimated"
    if "*" in value: return "not_calculable"
    if re.fullmatch(r"[+-]?(?:\d+(?:\.\d*)?|\.\d+)", value): return "numeric"
    return "invalid"

def normalized_mass_status(row):
    if row.get("mass_excess_source_status") is not None:
        return row["mass_excess_source_status"]
    value = row.get("mass_excess_keV")
    if isinstance(value, dict) and "status" in value:
        return value["status"]
    return row.get("mass_excess_source_status")

def expected_normalized_status(raw_status):
    return {"numeric": "unmarked_evaluated", "estimated": "estimated_marker", "blank": "missing", "not_calculable": "not_calculable", "invalid": "invalid"}[raw_status]

def nested_status_counts(rows):
    counts = {}
    for row in rows:
        for field, value in row.items():
            if isinstance(value, dict) and "status" in value:
                key = f"{field}:{value['status']}"
                counts[key] = counts.get(key, 0) + 1
    return counts

def ame_records(path):
    rows = []
    for line_no, line in enumerate(path.read_text().splitlines(), 1):
        if len(line) < 19: continue
        fields = [line[1:4].strip(), line[4:9].strip(), line[9:14].strip(), line[14:19].strip()]
        if not all(re.fullmatch(r"[+-]?\d+", x or "") for x in fields): continue
        nz, n, z, a = map(int, fields)
        rows.append((line_no, line, (z, n), a, line[28:42]))
    return rows

def nubase_records(path):
    rows = []
    for line_no, line in enumerate(path.read_text().splitlines(), 1):
        if not line or line.startswith("#"): continue
        key = (int(line[0:3]), int(line[4:7]), int(line[7:8]), line[16:17].strip())
        rows.append((line_no, line, key, line[18:31]))
    return rows

def main():
    base = ROOT / "external/reference_data"
    specs = [
        ("AME2026", base / "raw/ame2026/mass.mas26", base / "normalized/ame2026.jsonl", ame_records),
        ("NUBASE2026", base / "raw/nubase2026/nubase.mas26", base / "normalized/nubase2026.jsonl", nubase_records),
    ]
    out = {"seed": SEED, "sources": {}, "frozen_hashes": {}}
    for edition, raw, normalized, parser in specs:
        rows = parser(raw)
        keys = [r[2] for r in rows]
        out["sources"][edition] = {
            "bytes": raw.stat().st_size, "sha256": sha256(raw), "records": len(rows),
            "unique_keys": len(set(keys)), "duplicate_keys": len(keys) - len(set(keys)),
            "random_sample_lines": sorted(r[0] for r in random.Random(SEED + edition).sample(rows, 12)),
            "first_line": rows[0][0], "last_line": rows[-1][0],
            "mass_status": {s: sum(token_status(r[4 if edition == "AME2026" else 3]) == s for r in rows) for s in ("numeric", "estimated", "blank", "not_calculable", "invalid")},
        }
        if edition == "AME2026":
            out["sources"][edition]["A_equals_Z_plus_N"] = sum(r[3] == r[2][0] + r[2][1] for r in rows)
        norm = [json.loads(line) for line in normalized.read_text().splitlines() if line.strip()]
        assert len(norm) == len(rows), (edition, "normalized row count", len(norm), len(rows))
        by_line = {r[0]: r for r in rows}
        assert len(by_line) == len(rows), (edition, "duplicate source lines")
        assert {x["source_line"] for x in norm} == set(by_line), (edition, "source-line coverage")
        out["sources"][edition]["normalized_rows"] = len(norm)
        if edition == "AME2026":
            out["sources"][edition]["identity_matches"] = sum((by_line[x["source_line"]][2][0], by_line[x["source_line"]][2][1], by_line[x["source_line"]][3]) == (x["Z"], x["N"], x["A"]) for x in norm)
        else:
            out["sources"][edition]["identity_matches"] = sum(by_line[x["source_line"]][2] == (x["A"], x["Z"], int(x["state_code"]), x["state_symbol"]) for x in norm)
        out["sources"][edition]["raw_line_matches"] = sum(by_line[x["source_line"]][1] == x["raw_line"] for x in norm)
        status_pairs = []
        for x in norm:
            raw_status = token_status(by_line[x["source_line"]][4 if edition == "AME2026" else 3])
            normalized_status = normalized_mass_status(x)
            assert normalized_status == expected_normalized_status(raw_status), (edition, x["source_line"], raw_status, normalized_status)
            status_pairs.append((raw_status, normalized_status))
        out["sources"][edition]["mass_status_pairs"] = {f"{a}->{b}": status_pairs.count((a, b)) for a, b in sorted(set(status_pairs))}
        out["sources"][edition]["normalized_nested_status_counts"] = nested_status_counts(norm)
        audit_path = ROOT / "research/audits/I009_full_import_2026-12-07.json"
        audit = json.loads(audit_path.read_text())[edition]["status_counts"]
        out["sources"][edition]["i009_status_counts_match"] = out["sources"][edition]["normalized_nested_status_counts"] == {k: v for k, v in audit.items() if k != "records" and not k.startswith("mass_source:")}
        out["sources"][edition]["normalized_sha256"] = sha256(normalized)
    for rel in ("splits/r01r02_v1/frozen_manifest.json", "splits/r01r02_v1/nuclide_assignments.jsonl", "splits/r01r02_v1/mirror_pair_candidates.jsonl"):
        out["frozen_hashes"][rel] = sha256(base / rel)
    print(json.dumps(out, indent=2, sort_keys=True))

if __name__ == "__main__": main()
