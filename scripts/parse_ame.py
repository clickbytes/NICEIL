#!/usr/bin/env python3
"""Parse AME2020/2026 fixed-width mass tables to provenance-preserving JSONL."""
import argparse, json, re
from hashlib import sha256
from pathlib import Path

def numeric_token(token):
    token = token.strip()
    if not token:
        return {"value": None, "status": "blank"}
    if "*" in token:
        return {"value": None, "status": "not_calculable", "raw": token}
    estimated = "#" in token
    cleaned = token.replace("#", "")
    try:
        return {"value": float(cleaned), "status": "estimated" if estimated else "numeric", "raw": token}
    except ValueError:
        return {"value": None, "status": "invalid", "raw": token}

def parse_line(line, line_number):
    # The leading identity fields are fixed width. Numeric columns after them
    # are tokenized because short AME2026 values are not consistently padded to
    # the nominal field widths in every row. The split atomic-mass field is
    # preserved as its integer-u and micro-u components before normalization.
    line = line.rstrip("\n")
    if len(line) < 19 or not line[1:19].strip():
        return None
    try:
        nz, neutron, proton, mass_number = (
            int(line[start:end].strip())
            for start, end in ((1, 4), (4, 9), (9, 14), (14, 19))
        )
    except ValueError:
        return None
    tokens = line[28:].split()
    if len(tokens) not in (9, 10):
        raise ValueError(f"expected 9 or 10 numeric-tail tokens, found {len(tokens)}")
    record = {
        "source_line": line_number,
        "raw_line": line,
        "nz": nz,
        "N": neutron,
        "Z": proton,
        "A": mass_number,
        "element": line[20:23].strip(),
        "origin": line[23:27].strip(),
        "mass_excess_keV": numeric_token(tokens[0]),
        "mass_excess_unc_keV": numeric_token(tokens[1]),
        "binding_per_A_keV": numeric_token(tokens[2]),
        "binding_per_A_unc_keV": numeric_token(tokens[3]),
        "beta_type": tokens[4],
    }
    if len(tokens) == 10:
        beta_value, beta_unc, mass_integer_u, mass_fraction_micro_u, mass_unc = tokens[5:]
    else:
        beta_value, beta_unc = tokens[5], ""
        mass_integer_u, mass_fraction_micro_u, mass_unc = tokens[6:]
    record["beta_keV"] = numeric_token(beta_value)
    record["beta_unc_keV"] = numeric_token(beta_unc)
    record["mass_excess_source_status"] = (
        "estimated_marker" if record["mass_excess_keV"]["status"] == "estimated"
        else "unmarked_evaluated"
    )
    record["atomic_mass_integer_u_raw"] = mass_integer_u
    record["atomic_mass_fraction_micro_u"] = numeric_token(mass_fraction_micro_u)
    record["atomic_mass_unc_micro_u"] = numeric_token(mass_unc)
    try:
        fraction = record["atomic_mass_fraction_micro_u"]["value"]
        whole = float(mass_integer_u)
        record["atomic_mass_micro_u"] = {
            "value": whole * 1_000_000 + fraction if fraction is not None else None,
            "status": record["atomic_mass_fraction_micro_u"]["status"],
            "raw": f"{mass_integer_u} {mass_fraction_micro_u}",
        }
    except ValueError:
        record["atomic_mass_micro_u"] = {"value": None, "status": "invalid",
                                          "raw": f"{mass_integer_u} {mass_fraction_micro_u}"}
    record["estimated"] = any(
        value["status"] == "estimated"
        for value in record.values()
        if isinstance(value, dict)
    )
    return record

def main():
    ap=argparse.ArgumentParser(); ap.add_argument("source",type=Path); ap.add_argument("output",type=Path); args=ap.parse_args()
    manifest_path=args.source.with_suffix(args.source.suffix+".manifest.json")
    if not manifest_path.exists(): raise SystemExit(f"missing source manifest: {manifest_path}")
    manifest=json.loads(manifest_path.read_text())
    digest=sha256(args.source.read_bytes()).hexdigest()
    if manifest.get("sha256") != digest: raise SystemExit(f"source checksum mismatch: {args.source}")
    rows=[]; rejects=[]
    for n,line in enumerate(args.source.read_text(errors="replace").splitlines(),1):
        row=parse_line(line,n)
        if row: rows.append(row)
        elif re.match(r"^\s*[+-]?\d+\s+\d+\s+\d+\s+\d+\s+[A-Za-z]{1,3}",line): rejects.append({"source_line":n,"raw_line":line,"reason":"unparsed_data_like_line"})
    keys={}; duplicates=[]
    for r in rows:
        k=(r["Z"],r["N"],r["A"])
        if k in keys: duplicates.append({"key":k,"lines":[keys[k],r["source_line"]]})
        else: keys[k]=r["source_line"]
    args.output.parent.mkdir(parents=True,exist_ok=True)
    with args.output.open("w") as f:
        for r in rows: f.write(json.dumps(r,ensure_ascii=False)+"\n")
    report={"source":str(args.source),"source_sha256":digest,"parser_version":"AME-whitespace-tail-v2","output":str(args.output),"records":len(rows),"rejected_data_like_lines":rejects,"duplicate_keys":duplicates,"Z_min":min((r['Z'] for r in rows),default=None),"Z_max":max((r['Z'] for r in rows),default=None),"A_min":min((r['A'] for r in rows),default=None),"A_max":max((r['A'] for r in rows),default=None)}
    print(json.dumps(report,indent=2))

if __name__=="__main__": main()
