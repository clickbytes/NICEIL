#!/usr/bin/env python3
"""Parse NUBASE2026 fixed-width records; retain source fields and raw lines."""
import argparse, json, sys
from hashlib import sha256
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from parse_ame import numeric_token

def parse_line(line, line_number):
    # Slices follow the 1-based inclusive ranges in the official NUBASE header.
    source_raw=line.rstrip("\n")
    if len(source_raw) < 8 or not source_raw[:3].strip():
        return None
    raw=source_raw.ljust(209)
    try:
        A=int(raw[0:3]); zzi=raw[4:8].strip()
        Z=int(zzi[:3]); state_code=zzi[3:4] or "0"
    except ValueError:
        return None
    r={"source_line":line_number,"raw_line":source_raw,"A":A,"Z":Z,"state_code":state_code,
       "A_element":raw[11:16].strip(),"state_symbol":raw[16:17].strip(),
       "mass_excess_keV":numeric_token(raw[18:31]),"mass_excess_unc_keV":numeric_token(raw[31:42]),
       "excitation_keV":numeric_token(raw[42:54]),"excitation_unc_keV":numeric_token(raw[54:65]),
       "excitation_origin":raw[65:67].strip(),"isomer_order_uncertain":raw[67:68].strip()=="*",
       "isomer_order_reversed":raw[68:69].strip()=="&","half_life_raw":raw[69:78].strip(),
       "half_life_unit":raw[78:80].strip(),"half_life_unc_raw":raw[81:88].strip(),
       "spin_parity_isospin":raw[88:102].strip(),"ensdf_year":raw[102:104].strip(),
       "branching_raw":raw[119:209].strip()}
    mass_status = r["mass_excess_keV"]["status"]
    r["mass_excess_source_status"] = {
        "estimated": "estimated_marker",
        "numeric": "unmarked_evaluated",
        "blank": "missing",
        "not_calculable": "not_calculable",
        "invalid": "invalid",
    }[mass_status]
    # Keep half-life as source text: stbl, inequalities, and unit-dependent values
    # are not safely reducible to a single float without a unit/limit schema.
    def raw_value(value):
        return value.get("raw", "") if isinstance(value, dict) else value
    r["estimated"] = any("#" in raw_value(r[k]) for k in (
        "mass_excess_keV", "mass_excess_unc_keV", "excitation_keV",
        "excitation_unc_keV", "half_life_raw",
    ))
    return r

def main():
    ap=argparse.ArgumentParser(); ap.add_argument("source",type=Path); ap.add_argument("output",type=Path); args=ap.parse_args()
    manifest_path=args.source.with_suffix(args.source.suffix+".manifest.json")
    if not manifest_path.exists(): raise SystemExit(f"missing source manifest: {manifest_path}")
    manifest=json.loads(manifest_path.read_text())
    digest=sha256(args.source.read_bytes()).hexdigest()
    if manifest.get("sha256") != digest: raise SystemExit(f"source checksum mismatch: {args.source}")
    rows=[]; rejects=[]
    for n,line in enumerate(args.source.read_text(errors="replace").splitlines(),1):
        if line.startswith("#") or not line.strip(): continue
        row=parse_line(line,n)
        if row: rows.append(row)
        else: rejects.append({"source_line":n,"raw_line":line,"reason":"unparsed_data_line"})
    keys={}; duplicates=[]
    for r in rows:
        key=(r["Z"],r["A"],r["state_code"],r["state_symbol"])
        if key in keys: duplicates.append({"key":key,"lines":[keys[key],r["source_line"]]})
        else: keys[key]=r["source_line"]
    args.output.parent.mkdir(parents=True,exist_ok=True)
    with args.output.open("w") as f:
        for r in rows: f.write(json.dumps(r,ensure_ascii=False)+"\n")
    print(json.dumps({"source":str(args.source),"source_sha256":digest,"parser_version":"NUBASE-fixed-columns-v3","records":len(rows),"rejected":rejects,"duplicates":duplicates,"Z_min":min((r['Z'] for r in rows),default=None),"Z_max":max((r['Z'] for r in rows),default=None)},indent=2))
if __name__=="__main__": main()
