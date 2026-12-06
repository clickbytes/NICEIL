#!/usr/bin/env python3
"""I029 formula-only electron correction envelope; never reads project nuclide data."""
import hashlib, json
from collections import defaultdict

def be(z):
    return 14.4381*z**2.39 + 1.55468e-6*z**5.35

def main():
    hydrogen=13.598434
    rows=[]
    for z in range(1,119):
        for n in range(z+1,119):
            delta=-be(z)+be(n)+(z-n)*hydrogen
            rows.append((z,n,delta))
    by_band=defaultdict(list)
    for z,n,d in rows:
        band=f"{((z-1)//20)*20+1}-{min(((z-1)//20+1)*20,118)}"
        by_band[band].append(d)
    out={"formula":"Be(Z)=14.4381 Z^2.39 + 1.55468e-6 Z^5.35 eV",
         "correction":"delta_e= -Be(Z)+Be(N)+(Z-N)Be(H)","Be_H_eV":hydrogen,
         "domain":"all integer mirror coordinates 1<=Z<N<=118; not an eligible-pair sample",
         "pair_count":len(rows),"delta_min_eV":min(x[2] for x in rows),
         "delta_max_eV":max(x[2] for x in rows),
         "max_absolute_delta_eV":max(rows,key=lambda x:abs(x[2])),
         "by_Z_band_eV":{},"pairwise_conservative_scale_eV":300,
         "input_data_read":False}
    out["max_absolute_delta_eV"]={"Z":max(rows,key=lambda x:abs(x[2]))[0],"N":max(rows,key=lambda x:abs(x[2]))[1],"delta":max(rows,key=lambda x:abs(x[2]))[2]}
    for band,vals in sorted(by_band.items()):out["by_Z_band_eV"][band]={"count":len(vals),"min":min(vals),"max":max(vals)}
    src="NIST ASD/CODATA neutral H ionization energy 13.598434 eV; AME2026 electronic binding formula"
    out["provenance_note_sha256"]=hashlib.sha256(src.encode()).hexdigest()
    print(json.dumps(out,indent=2,sort_keys=True))
if __name__=="__main__":main()
