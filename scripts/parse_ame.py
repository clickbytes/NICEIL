#!/usr/bin/env python3
"""Parse AME2020/2026 fixed-width mass tables to provenance-preserving JSONL."""
import argparse, json, re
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
    # AME2020/2026 share this published fixed-width field layout.
    # Formatted fixed-point fields are retained verbatim, including # and *.
    spans = {
        "nz": (1, 4), "N": (4, 9), "Z": (9, 14), "A": (14, 19),
        "element": (20, 23), "origin": (23, 27),
        "mass_excess_keV": (28, 42), "mass_excess_unc_keV": (42, 54),
        "binding_per_A_keV": (54, 67), "binding_per_A_unc_keV": (68, 78),
        "beta_type": (79, 81), "beta_keV": (81, 94), "beta_unc_keV": (94, 105),
        "atomic_mass_micro_u": (110, 123), "atomic_mass_unc_micro_u": (123, 135),
    }
    if len(line) < 120 or not line[1:19].strip():
        return None
    record = {"source_line": line_number, "raw_line": line.rstrip("\n")}
    try:
        for key in ("nz", "N", "Z", "A"):
            record[key] = int(line[slice(*spans[key])].strip())
    except ValueError:
        return None
    record["element"] = line[slice(*spans["element"])].strip()
    record["origin"] = line[slice(*spans["origin"])].strip()
    for key in ("mass_excess_keV", "mass_excess_unc_keV", "binding_per_A_keV", "binding_per_A_unc_keV", "beta_keV", "beta_unc_keV", "atomic_mass_micro_u", "atomic_mass_unc_micro_u"):
        record[key] = numeric_token(line[slice(*spans[key])])
    record["beta_type"] = line[slice(*spans["beta_type"])].strip()
    record["estimated"] = any(v["status"] == "estimated" for k,v in record.items() if isinstance(v,dict))
    return record

def main():
    ap=argparse.ArgumentParser(); ap.add_argument("source",type=Path); ap.add_argument("output",type=Path); args=ap.parse_args()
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
    report={"source":str(args.source),"output":str(args.output),"records":len(rows),"rejected_data_like_lines":rejects,"duplicate_keys":duplicates,"Z_min":min((r['Z'] for r in rows),default=None),"Z_max":max((r['Z'] for r in rows),default=None),"A_min":min((r['A'] for r in rows),default=None),"A_max":max((r['A'] for r in rows),default=None)}
    print(json.dumps(report,indent=2))

if __name__=="__main__": main()
