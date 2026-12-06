#!/usr/bin/env python3
"""Read-only streaming comparator for the preregistered AME covariance DB.

Usage: compare_ame_covariance_independent.py DB TABLE SOURCE_LINE RAW_LINE NUCLIDE1 NUCLIDE2 COVARIANCE
The pinned database SHA-256 is checked before SQLite is opened. Canonical rows
are ordered by source line and encode line, pair codes, exact float64 bits, and
length-prefixed raw line bytes. Output contains aggregates and hashes only.
"""
import hashlib
import math
import os
import sqlite3
import struct
import sys

PINNED_DB_SHA256 = "77fda8ba8c247a0736f0a21a4e441b890d2bab34f14b3267cb2aebad64ab1cc6"
EXPECTED_UNIT = "nano-amu**2"


def quote_identifier(value):
    if not value or "\x00" in value:
        raise ValueError("invalid SQLite identifier")
    return '"' + value.replace('"', '""') + '"'


def hash_file(path):
    digest = hashlib.sha256()
    with open(path, "rb") as source:
        for block in iter(lambda: source.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def main(argv):
    if len(argv) != 8:
        raise SystemExit(__doc__)
    db_path, table, line_col, raw_col, a_col, b_col, value_col = argv[1:]
    db_sha256 = hash_file(db_path)
    if db_sha256 != PINNED_DB_SHA256:
        raise SystemExit("SQLite database SHA-256 does not match preregistered pin")

    qt, qline, qraw, qa, qb, qv = map(
        quote_identifier, (table, line_col, raw_col, a_col, b_col, value_col)
    )
    uri = "file:" + os.path.abspath(db_path).replace("?", "%3f").replace("#", "%23") + "?mode=ro"
    conn = sqlite3.connect(uri, uri=True)
    try:
        cur = conn.execute(
            f"SELECT {qline}, {qraw}, {qa}, {qb}, {qv} FROM {qt} ORDER BY {qline}"
        )
        digest = hashlib.sha256()
        rows = unique = duplicate_pair_rows = diagonal = lower = upper = 0
        seen_pairs = set()
        previous_line = None
        duplicate_lines = 0
        while True:
            batch = cur.fetchmany(8192)
            if not batch:
                break
            for raw_line_no, raw_bytes, raw_a, raw_b, raw_value in batch:
                if isinstance(raw_line_no, bool):
                    raise ValueError("source line must be an integer")
                line_no = int(raw_line_no)
                if line_no != raw_line_no or line_no < 1:
                    raise ValueError("source line must be a positive integer")
                if previous_line is not None and line_no <= previous_line:
                    duplicate_lines += 1
                previous_line = line_no
                if isinstance(raw_bytes, str):
                    raw = raw_bytes.encode("utf-8", "strict")
                elif isinstance(raw_bytes, (bytes, bytearray, memoryview)):
                    raw = bytes(raw_bytes)
                else:
                    raise ValueError("raw-line field must be UTF-8 text or bytes")
                if isinstance(raw_a, bool) or isinstance(raw_b, bool):
                    raise ValueError("nuclide keys must be integer-coded values")
                a, b = int(raw_a), int(raw_b)
                if a != raw_a or b != raw_b:
                    raise ValueError("nuclide keys must be integer-coded values")
                value = float(raw_value)
                if not math.isfinite(value):
                    raise ValueError("non-finite covariance encountered")
                pair = (a, b)
                if pair in seen_pairs:
                    duplicate_pair_rows += 1
                else:
                    seen_pairs.add(pair)
                    unique += 1
                if a == b:
                    diagonal += 1
                elif a > b:
                    lower += 1
                else:
                    upper += 1
                digest.update(struct.pack(">QqqdQ", line_no, a, b, value, len(raw)))
                digest.update(raw)
                rows += 1

        print(f"sqlite_sha256={db_sha256}")
        print(f"unit={EXPECTED_UNIT}")
        print(f"sqlite_rows={rows}")
        print(f"unique_pairs={unique}")
        print(f"duplicate_pair_rows={duplicate_pair_rows}")
        print(f"duplicate_source_line_rows={duplicate_lines}")
        print(f"diagonal_rows={diagonal}")
        print(f"lower_triangle_rows={lower}")
        print(f"upper_triangle_rows={upper}")
        print(f"canonical_sha256={digest.hexdigest()}")
        if duplicate_pair_rows or duplicate_lines:
            raise SystemExit("duplicate pair/source-line rows found; audit fails")
    finally:
        conn.close()


if __name__ == "__main__":
    main(sys.argv)
