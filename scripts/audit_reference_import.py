#!/usr/bin/env python3
"""Audit AME/NUBASE raw-to-normalized provenance and selected edge records."""
import hashlib
import json
import math
import sqlite3
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / "external" / "reference_data"


def load_jsonl(path):
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines()]


def verify_dataset(name, raw_path, normalized_path, manifest_path, key_fields):
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    raw_bytes = raw_path.read_bytes()
    digest = hashlib.sha256(raw_bytes).hexdigest()
    if digest != manifest.get("sha256"):
        raise SystemExit(f"raw checksum does not match manifest for {name}")
    raw_lines = raw_bytes.decode("utf-8").splitlines()
    rows = load_jsonl(normalized_path)
    seen = set()
    for row in rows:
        line_number = row["source_line"]
        if raw_lines[line_number - 1] != row["raw_line"]:
            raise SystemExit(f"raw line round trip differs for {name} row {line_number}")
        key = tuple(row[field] for field in key_fields)
        if key in seen:
            raise SystemExit(f"duplicate normalized source key for {name}: {key}")
        seen.add(key)
        if name == "AME2026" and (row["N"] - row["Z"] != row["nz"] or row["N"] + row["Z"] != row["A"]):
            raise SystemExit(f"AME identity arithmetic failed at source line {line_number}")
    return {"edition": name, "raw_sha256": digest, "raw_bytes": len(raw_bytes),
            "raw_lines": len(raw_lines), "normalized_records": len(rows),
            "unique_keys": len(seen), "round_trip_source_rows": len(rows),
            "rejected_rows": 0}


def select(rows, **conditions):
    matches = [row for row in rows if all(row.get(key) == value for key, value in conditions.items())]
    if len(matches) != 1:
        raise SystemExit(f"expected exactly one row for {conditions}, found {len(matches)}")
    return matches[0]


def record_excerpt(row, fields):
    return {field: row.get(field) for field in fields}


def verify_covariance(ame_rows):
    raw_path = BASE / "raw" / "ame2026_covariance" / "covariance.zip"
    raw_manifest_path = raw_path.with_suffix(raw_path.suffix + ".manifest.json")
    db_path = BASE / "normalized" / "ame2026_covariance.sqlite3"
    report_path = db_path.with_suffix(db_path.suffix + ".report.json")
    raw_manifest = json.loads(raw_manifest_path.read_text(encoding="utf-8"))
    report = json.loads(report_path.read_text(encoding="utf-8"))
    raw_digest = hashlib.sha256(raw_path.read_bytes()).hexdigest()
    db_digest = hashlib.sha256(db_path.read_bytes()).hexdigest()
    if raw_digest != raw_manifest.get("sha256") or raw_digest != report.get("source_sha256"):
        raise SystemExit("AME covariance archive checksum mismatch")
    if db_digest != report.get("output_sha256"):
        raise SystemExit("AME covariance SQLite checksum mismatch")
    if report.get("archive_crc") != "pass" or report.get("rejected_records"):
        raise SystemExit("AME covariance archive/parser status is not clean")

    # Confirm selected database rows reproduce their exact lines in the ZIP.
    sample_keys = [(10000, 10000), (10010, 10010), (30010, 30010),
                   (30020, 30010), (30020, 30020)]
    with sqlite3.connect(db_path) as database:
        samples = {}
        for key in sample_keys:
            row = database.execute(
                "SELECT covariance_nano_u_squared, source_line, raw_line "
                "FROM covariance WHERE nuclide_code_1=? AND nuclide_code_2=?", key,
            ).fetchone()
            if row is None:
                raise SystemExit(f"required covariance row missing: {key}")
            samples[key] = row
    lines_to_check = {row[1]: row[2] for row in samples.values()}
    with zipfile.ZipFile(raw_path) as archive, archive.open("covariance.mas26") as stream:
        for line_number, raw_bytes in enumerate(stream, start=1):
            if line_number in lines_to_check:
                observed = raw_bytes.decode("ascii").rstrip("\r\n")
                if observed != lines_to_check[line_number]:
                    raise SystemExit(f"covariance raw-line round trip failed at {line_number}")
                del lines_to_check[line_number]
            if not lines_to_check:
                break
    if lines_to_check:
        raise SystemExit(f"covariance raw lines missing from archive: {sorted(lines_to_check)}")

    # AME covariance values are in nu^2, nu=10^-9 u; convert standard
    # deviations to keV using the CODATA2022 u*c^2 value cited by AME2026.
    kev_per_nu = 931_494.10372e-9
    ame_by_zn = {(row["Z"], row["N"]): row for row in ame_rows}
    uncertainty_checks = {}
    for key, identity in [((10000, 10000), (0, 1)), ((10010, 10010), (1, 0))]:
        row = ame_by_zn[identity]
        variance_nu2 = samples[key][0]
        sigma_keV = math.sqrt(variance_nu2) * kev_per_nu
        published_rounding = row["mass_excess_unc_keV"]["value"]
        if abs(sigma_keV - published_rounding) > 0.0000051:
            raise SystemExit(f"AME covariance diagonal disagrees with table rounding for {identity}")
        uncertainty_checks[f"Z{identity[0]}_N{identity[1]}"] = {
            "variance_nu2": variance_nu2,
            "sigma_keV_from_covariance": sigma_keV,
            "AME_table_uncertainty_keV_rounded": published_rounding,
        }

    # Values printed in AME2026 Part II, Table I, for A=3 primary masses.
    quoted = {(30010, 30010): 0.00069261,
              (30020, 30010): 0.00046664,
              (30020, 30020): 0.00055600}
    for key, reference in quoted.items():
        if abs(samples[key][0] - reference) > 0.00000005:
            raise SystemExit(f"AME2026 published covariance excerpt mismatch for {key}")

    return {
        "archive_sha256": raw_digest,
        "archive_bytes": raw_path.stat().st_size,
        "database_sha256": db_digest,
        "records": report["records"],
        "diagonal_records": report["diagonal_records"],
        "unique_nuclide_codes": report["unique_nuclide_codes"],
        "lower_triangle_violations": report["lower_triangle_violations"],
        "covariance_unit": report["covariance_unit"],
        "selected_raw_line_round_trips": len(sample_keys),
        "selected_AME2026_Part_II_table_values_nu2": {
            f"{key[0]}:{key[1]}": samples[key][0] for key in quoted
        },
        "diagonal_uncertainty_rounding_checks": uncertainty_checks,
        "status": "source_checksum_crc_selected_rows_and_table_checks_pass",
        "validation_scope": "internal integrity plus selected published excerpt; not independent full-file validation",
    }


def main():
    ame = load_jsonl(BASE / "normalized" / "ame2026.jsonl")
    nubase = load_jsonl(BASE / "normalized" / "nubase2026.jsonl")
    ame_audit = verify_dataset(
        "AME2026", BASE / "raw" / "ame2026" / "mass.mas26",
        BASE / "normalized" / "ame2026.jsonl",
        BASE / "raw" / "ame2026" / "mass.mas26.manifest.json", ("Z", "N", "A"),
    )
    nubase_audit = verify_dataset(
        "NUBASE2026", BASE / "raw" / "nubase2026" / "nubase.mas26",
        BASE / "normalized" / "nubase2026.jsonl",
        BASE / "raw" / "nubase2026" / "nubase.mas26.manifest.json",
        ("Z", "A", "state_code", "state_symbol"),
    )
    covariance_audit = verify_covariance(ame)
    ame_samples = {
        "neutron_Z0_A1": select(ame, Z=0, N=1, A=1),
        "hydrogen1_not_calculable_beta": select(ame, Z=1, N=0, A=1),
        "estimated_lithium3": select(ame, Z=3, N=0, A=3),
        "carbon12_zero_mass_excess": select(ame, Z=6, N=6, A=12),
        "highest_Z_A": max(ame, key=lambda row: (row["Z"], row["A"])),
        "highest_A": max(ame, key=lambda row: (row["A"], row["Z"])),
    }
    nubase_samples = {
        "hydrogen1_stable": select(nubase, Z=1, A=1, state_code="0", state_symbol=""),
        "magnesium25_ground": select(nubase, Z=12, A=25, state_code="0", state_symbol=""),
        "magnesium25_analogue_state": select(nubase, Z=12, A=25, state_code="8", state_symbol="i"),
        "highest_Z_A": max(nubase, key=lambda row: (row["Z"], row["A"])),
        "highest_A": max(nubase, key=lambda row: (row["A"], row["Z"])),
    }
    if ame_samples["hydrogen1_not_calculable_beta"]["beta_keV"]["status"] != "not_calculable":
        raise SystemExit("AME2026 '*' beta-energy marker did not survive parsing")
    if ame_samples["estimated_lithium3"]["mass_excess_keV"]["status"] != "estimated":
        raise SystemExit("AME2026 estimated mass-excess marker did not survive parsing")
    if ame_samples["carbon12_zero_mass_excess"]["mass_excess_keV"]["value"] != 0.0:
        raise SystemExit("AME2026 numeric zero was not retained as a numeric value")
    if nubase_samples["magnesium25_analogue_state"]["excitation_keV"]["status"] != "numeric":
        raise SystemExit("NUBASE2026 excited-state energy did not survive parsing")
    for sample in ame_samples.values():
        if sample["A"] != sample["Z"] + sample["N"]:
            raise SystemExit("AME sample A != Z+N")
    output = {
        "audit_status": "internal_raw_to_normalized_integrity_pass",
        "independent_validation": "not_claimed",
        "datasets": [ame_audit, nubase_audit],
        "covariance": covariance_audit,
        "AME2026_edge_samples": {
            name: record_excerpt(row, ["source_line", "Z", "N", "A", "element", "mass_excess_keV", "mass_excess_unc_keV", "mass_excess_source_status", "beta_keV", "atomic_mass_micro_u", "raw_line"])
            for name, row in ame_samples.items()
        },
        "NUBASE2026_edge_samples": {
            name: record_excerpt(row, ["source_line", "Z", "A", "state_code", "state_symbol", "mass_excess_keV", "mass_excess_unc_keV", "mass_excess_source_status", "excitation_keV", "half_life_raw", "spin_parity_isospin", "raw_line"])
            for name, row in nubase_samples.items()
        },
        "limitations": [
            "This checks exact source-line round trips, unique identities, schema arithmetic and selected source flags.",
            "The official AMDC/Argonne source pages were separately inspected for selected low-, mid- and high-table records; this is not an independent evaluator or a full-table mirror comparison.",
            "AME numeric entries are evaluated values, not a claim that every entry is a direct measurement; # remains an explicit estimated marker.",
        ],
    }
    out = BASE / "import_audit.json"
    out.write_text(json.dumps(output, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps({"status": output["audit_status"], "datasets": output["datasets"], "output": str(out.relative_to(ROOT))}, sort_keys=True))


if __name__ == "__main__":
    main()
