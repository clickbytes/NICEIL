#!/usr/bin/env python3
"""Fetch official NICEIL mass-table snapshots with provenance manifests.

Usage: python3 scripts/fetch_reference_data.py
Requires network access. Existing files are never overwritten.
"""
import argparse
from datetime import datetime, timezone
from hashlib import sha256
from pathlib import Path
from urllib.request import Request, urlopen
import json

ROOT = Path(__file__).resolve().parents[1]
RAW_ROOT = ROOT / "external" / "reference_data" / "raw"
CURRENT_SOURCES = {
    "AME2026": {
        "url": "https://amdc.impcas.ac.cn/masstables/Ame2026/mass.mas26",
        "source_page": "https://amdc.impcas.ac.cn/web/masseval.html",
    },
    "NUBASE2026": {
        "url": "https://amdc.impcas.ac.cn/masstables/Ame2026/nubase.mas26",
        "source_page": "https://amdc.impcas.ac.cn/web/nubase_en.html",
    },
    "AME2026_COVARIANCE": {
        "url": "https://amdc.impcas.ac.cn/masstables/Ame2026/covariance.zip",
        "source_page": "https://amdc.impcas.ac.cn/web/masseval.html",
    },
}
HISTORICAL_SOURCES = {
    "AME2020": {
        "url": "https://amdc.impcas.ac.cn/masstables/Ame2020/mass_1.mas20",
        "source_page": "https://amdc.impcas.ac.cn/web/masseval.html",
    },
    "NUBASE2020": {
        "url": "https://amdc.impcas.ac.cn/masstables/Ame2020/nubase_4.mas20",
        "source_page": "https://amdc.impcas.ac.cn/web/nubase_en.html",
    },
}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--include-historical", action="store_true",
                        help="also fetch AME2020/NUBASE2020 for version-lineage audits")
    args = parser.parse_args()
    sources = dict(CURRENT_SOURCES)
    if args.include_historical:
        sources.update(HISTORICAL_SOURCES)

    for edition, source in sources.items():
        url = source["url"]
        dest = RAW_ROOT / edition.lower() / url.rsplit("/", 1)[-1]
        dest.parent.mkdir(parents=True, exist_ok=True)
        manifest_path = dest.with_suffix(dest.suffix + ".manifest.json")
        if dest.exists():
            if not manifest_path.exists():
                raise SystemExit(f"Existing source has no manifest; refusing to overwrite: {dest}")
            old_manifest = json.loads(manifest_path.read_text())
            digest = sha256(dest.read_bytes()).hexdigest()
            if old_manifest.get("sha256") != digest:
                raise SystemExit(f"Existing source checksum differs from its manifest: {dest}")
            print(json.dumps({"edition": edition, "status": "already_present",
                              "raw_filename": str(dest.relative_to(ROOT)),
                              "byte_count": dest.stat().st_size, "sha256": digest}, sort_keys=True))
            continue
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
            "official_source_page": source["source_page"],
            "final_url": final_url,
            "retrieved_utc": datetime.now(timezone.utc).isoformat(),
            "raw_filename": str(dest.relative_to(ROOT)),
            "byte_count": len(payload),
            "sha256": sha256(payload).hexdigest(),
            "content_type": content_type,
            "access_terms": (
                "Official pages request citation of the evaluation paper rather than the electronic file. "
                "No explicit file license was identified on the source page; retained locally and not redistributed."
            ),
        }
        manifest_path.write_text(json.dumps(manifest, indent=2) + "\n")
        print(json.dumps(manifest, sort_keys=True))

if __name__ == "__main__":
    main()
