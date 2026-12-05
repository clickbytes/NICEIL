#!/usr/bin/env python3
"""Fetch official NICEIL mass-table snapshots with provenance manifests.

Usage: python3 scripts/fetch_reference_data.py
Requires network access. Existing files are never overwritten.
"""
from datetime import datetime, timezone
from hashlib import sha256
from pathlib import Path
from urllib.request import Request, urlopen
import json

ROOT = Path(__file__).resolve().parents[1]
SOURCES = {
    "AME2026": "https://www.anl.gov/sites/www/files/2026-11/mass.mas26.txt",
    "NUBASE2026": "https://www.anl.gov/sites/www/files/2026-11/nubase.mas26.txt",
    "AME2020": "https://amdc.impcas.ac.cn/masstables/Ame2020/mass_1.mas20",
}

def main():
    for edition, url in SOURCES.items():
        dest = ROOT / "data" / "raw" / edition.lower() / url.rsplit("/", 1)[-1]
        dest.parent.mkdir(parents=True, exist_ok=True)
        if dest.exists():
            raise SystemExit(f"Refusing to overwrite existing source: {dest}")
        req = Request(url, headers={"User-Agent": "NICEIL research data acquisition; contact: project maintainer"})
        with urlopen(req, timeout=30) as response:
            payload = response.read()
            final_url = response.geturl()
            content_type = response.headers.get("Content-Type")
        if not payload or b"<html" in payload[:500].lower():
            raise SystemExit(f"Response does not look like a data table: {edition}")
        dest.write_bytes(payload)
        manifest = {
            "edition": edition,
            "source_url": url,
            "final_url": final_url,
            "retrieved_utc": datetime.now(timezone.utc).isoformat(),
            "raw_filename": str(dest.relative_to(ROOT)),
            "byte_count": len(payload),
            "sha256": sha256(payload).hexdigest(),
            "content_type": content_type,
            "access_terms": "See official source page and cited evaluation paper; verify before redistribution.",
        }
        (dest.with_suffix(dest.suffix + ".manifest.json")).write_text(json.dumps(manifest, indent=2) + "\n")
        print(json.dumps(manifest, sort_keys=True))

if __name__ == "__main__":
    main()
