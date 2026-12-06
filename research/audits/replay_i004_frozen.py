#!/usr/bin/env python3
"""Replay the frozen I004 audit without replacing later local NUBASE output."""

import hashlib
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
FROZEN_NUBASE_PARSER_COMMIT = "bd45dac"
FROZEN_NUBASE_SHA256 = "5ed6d91b6078dd3178e70bb24c06da5e11d8876641433e8374c7f7829eef4b1c"
I004_SHA256 = "6d55a47be0f5137dc4cfc752ee35c040a74af38fb1ffb954675043e00c5bd5c4"


def sha256(data):
    return hashlib.sha256(data).hexdigest()


def symlink(source, target, *, directory=False):
    target.parent.mkdir(parents=True, exist_ok=True)
    target.symlink_to(source, target_is_directory=directory)


def main():
    data_root = ROOT / "external/reference_data"
    raw_nubase = data_root / "raw/nubase2026/nubase.mas26"
    normalized_nubase = data_root / "normalized/nubase2026.jsonl"
    manifest = json.loads((data_root / "splits/r01r02_v1/frozen_manifest.json").read_text())
    current_nubase_sha = sha256(normalized_nubase.read_bytes())

    with tempfile.TemporaryDirectory(prefix="niceil-i004-replay-") as temp:
        overlay = Path(temp)
        external = overlay / "external/reference_data"
        normalized = external / "normalized"
        normalized.mkdir(parents=True)
        for subdir in ("raw", "model_audits", "splits"):
            (external / subdir).mkdir(parents=True, exist_ok=True)
        for rel in ("raw/ame2003", "raw/ame2012", "model_audits/i003", "splits/r01r02_v1"):
            symlink(data_root / rel, external / rel, directory=True)
        for filename in ("ame2026_covariance.sqlite3", "ame2026.jsonl"):
            symlink(data_root / "normalized" / filename, normalized / filename)

        scripts = overlay / "scripts"
        scripts.mkdir()
        shutil.copy2(ROOT / "scripts/audit_i004.py", scripts / "audit_i004.py")
        for filename in ("parse_ame.py", "freeze_symmetry_dataset.py"):
            symlink(ROOT / "scripts" / filename, scripts / filename)

        prereg = overlay / "research/preregistrations"
        prereg.mkdir(parents=True)
        for filename in ("R01_R02_symmetry_v1.md", "R01_R02_symmetry_v1.0.1.md"):
            symlink(ROOT / "research/preregistrations" / filename, prereg / filename)

        with tempfile.TemporaryDirectory(prefix="niceil-nubase-v2-") as parser_temp:
            parser_dir = Path(parser_temp)
            for filename in ("parse_nubase.py", "parse_ame.py"):
                blob = subprocess.run(
                    ["git", "show", f"{FROZEN_NUBASE_PARSER_COMMIT}:scripts/{filename}"],
                    cwd=ROOT,
                    check=True,
                    capture_output=True,
                ).stdout
                (parser_dir / filename).write_bytes(blob)
            frozen_normalized = parser_dir / "nubase2026.jsonl"
            subprocess.run(
                [sys.executable, str(parser_dir / "parse_nubase.py"), str(raw_nubase), str(frozen_normalized)],
                cwd=ROOT,
                check=True,
                capture_output=True,
            )
            frozen_bytes = frozen_normalized.read_bytes()
        frozen_sha = sha256(frozen_bytes)
        if frozen_sha != FROZEN_NUBASE_SHA256:
            raise SystemExit(f"reconstructed NUBASE v2 hash mismatch: {frozen_sha}")
        (normalized / "nubase2026.jsonl").write_bytes(frozen_bytes)

        replay = subprocess.run(
            [sys.executable, "-B", str(scripts / "audit_i004.py")],
            cwd=overlay,
            check=True,
            capture_output=True,
        ).stdout

    expected = (ROOT / "research/outputs/i004/coverage.json").read_bytes()
    if sha256(expected) != I004_SHA256:
        raise SystemExit("stored I004 artifact hash differs from its report")
    if replay != expected:
        raise SystemExit("replayed I004 output differs from the stored artifact")

    print(f"I004 frozen replay passed; artifact SHA-256={I004_SHA256}")
    print(f"Reconstructed frozen NUBASE v2 SHA-256={frozen_sha}")
    print(f"Current local NUBASE normalized SHA-256={current_nubase_sha}")
    print("The later local NUBASE file was not modified.")


if __name__ == "__main__":
    main()
