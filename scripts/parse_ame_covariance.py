#!/usr/bin/env python3
"""Import the AME covariance archive into a provenance-preserving SQLite table."""
import argparse
import hashlib
import json
import sqlite3
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PARSER_VERSION = "AME-covariance-sparse-sqlite-v1"


def sha256(path):
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    manifest_path = args.source.with_suffix(args.source.suffix + ".manifest.json")
    if not manifest_path.exists():
        raise SystemExit(f"missing source manifest: {manifest_path}")
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    source_hash = sha256(args.source)
    if source_hash != manifest.get("sha256"):
        raise SystemExit(f"source checksum mismatch: {args.source}")
    if args.output.exists():
        raise SystemExit(f"refusing to overwrite covariance database: {args.output}")
    args.output.parent.mkdir(parents=True, exist_ok=True)
    archive = zipfile.ZipFile(args.source)
    if archive.namelist() != ["covariance.mas26"]:
        raise SystemExit(f"unexpected covariance archive members: {archive.namelist()}")
    member_bytes = archive.getinfo("covariance.mas26").file_size
    if archive.testzip() is not None:
        raise SystemExit("covariance archive CRC check failed")

    database = sqlite3.connect(args.output)
    database.execute("PRAGMA journal_mode=DELETE")
    database.execute("PRAGMA synchronous=OFF")
    database.execute("""
        CREATE TABLE covariance (
            nuclide_code_1 INTEGER NOT NULL,
            nuclide_code_2 INTEGER NOT NULL,
            covariance_nano_u_squared REAL NOT NULL,
            source_line INTEGER NOT NULL,
            raw_line TEXT NOT NULL,
            PRIMARY KEY (nuclide_code_1, nuclide_code_2)
        )
    """)
    batch = []
    row_count = 0
    diagonal_count = 0
    lower_triangle_violations = 0
    rejected = []
    code_values = set()
    try:
        with archive.open("covariance.mas26") as stream:
            for line_number, raw_bytes in enumerate(stream, start=1):
                raw_line = raw_bytes.decode("ascii").rstrip("\r\n")
                parts = raw_line.split()
                if len(parts) != 3:
                    if not raw_line.strip() or line_number <= 5:
                        continue
                    rejected.append({"source_line": line_number, "raw_line": raw_line, "reason": "expected_three_columns"})
                    continue
                try:
                    code_1, code_2 = int(parts[0]), int(parts[1])
                    value = float(parts[2])
                except ValueError:
                    if line_number <= 5:
                        continue
                    rejected.append({"source_line": line_number, "raw_line": raw_line, "reason": "invalid_numeric_field"})
                    continue
                if code_1 < code_2:
                    lower_triangle_violations += 1
                if code_1 == code_2:
                    diagonal_count += 1
                code_values.update((code_1, code_2))
                batch.append((code_1, code_2, value, line_number, raw_line))
                if len(batch) >= 50000:
                    try:
                        database.executemany("INSERT INTO covariance VALUES (?, ?, ?, ?, ?)", batch)
                    except sqlite3.IntegrityError as error:
                        raise SystemExit(f"duplicate covariance key near source line {line_number}: {error}")
                    row_count += len(batch)
                    batch.clear()
            if batch:
                try:
                    database.executemany("INSERT INTO covariance VALUES (?, ?, ?, ?, ?)", batch)
                except sqlite3.IntegrityError as error:
                    raise SystemExit(f"duplicate covariance key near source line {line_number}: {error}")
                row_count += len(batch)
        database.execute("CREATE INDEX covariance_by_second_code ON covariance(nuclide_code_2)")
        database.commit()
    finally:
        database.close()
        archive.close()
    report = {
        "source_archive": str(args.source),
        "source_sha256": source_hash,
        "source_member": "covariance.mas26",
        "source_member_bytes": member_bytes,
        "output_database": str(args.output),
        "output_sha256": sha256(args.output),
        "parser_version": PARSER_VERSION,
        "covariance_unit": "(10^-9 u)^2, per the member header 'nano-amu**2'",
        "records": row_count,
        "diagonal_records": diagonal_count,
        "unique_nuclide_codes": len(code_values),
        "lower_triangle_violations": lower_triangle_violations,
        "rejected_records": rejected,
        "archive_crc": "pass",
    }
    report_path = args.output.with_suffix(args.output.suffix + ".report.json")
    report_path.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    if rejected:
        raise SystemExit(f"covariance parser rejected {len(rejected)} rows; see {report_path}")
    print(json.dumps({key: report[key] for key in ("records", "diagonal_records", "unique_nuclide_codes", "lower_triangle_violations", "output_sha256")}, sort_keys=True))


if __name__ == "__main__":
    main()
