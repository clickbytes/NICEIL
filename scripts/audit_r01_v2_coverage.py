#!/usr/bin/env python3
"""Coverage and lineage audit for candidate R01 v2; never reads frozen outcomes."""
import json
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from parse_ame import parse_line
from i006_disagreement_atlas import load, sha256, OUT


def historical_keys(path):
    keys = set()
    for i, line in enumerate(path.read_text(errors="replace").splitlines(), 1):
        r = parse_line(line, i)
        if r and r["mass_excess_source_status"] == "unmarked_evaluated":
            keys.add((r["Z"], r["N"]))
    return keys


def run():
    fp, hp, frdm, hfb, _, _ = load()
    ame_path = ROOT / "external/reference_data/normalized/ame2026.jsonl"
    ame26 = []
    for line in ame_path.read_text().splitlines():
        r = json.loads(line)
        if r["mass_excess_source_status"] == "unmarked_evaluated":
            ame26.append((int(r["Z"]), int(r["N"]), int(r["A"])))
    hist03 = historical_keys(ROOT / "external/reference_data/raw/ame2003/mass.mas03")
    hist12 = historical_keys(ROOT / "external/reference_data/raw/ame2012/mass.mas12")
    masses = {"FRDM2012": set(frdm), "HFB-24": set(hfb)}
    out = {"scope": "coverage/provenance only; no frozen holdout keys or outcomes read",
           "ame2026": {"eligible_unmarked_rows":len(ame26), "input_sha256":sha256(ame_path)},
           "historical_evaluations": {
               "AME2003": {"unmarked_keys":len(hist03), "sha256":sha256(ROOT/"external/reference_data/raw/ame2003/mass.mas03")},
               "AME2012": {"unmarked_keys":len(hist12), "sha256":sha256(ROOT/"external/reference_data/raw/ame2012/mass.mas12")}},
           "model_domain": {"FRDM2012":len(frdm),"HFB-24":len(hfb)},
           "candidate_observables": {},
           "training_lineage": {
               "FRDM2012": "source paper reports adjustment to 2,149 AME2003 masses; exact published row list not recovered, so AME2003 overlap is a conservative proxy, not a complete fit-membership record",
               "HFB-24": "BRUSLIB/source reports fit to 2,353 AME2012 masses with Z,N>=8; exact published row list not recovered, so AME2012 overlap is a conservative proxy, not a complete fit-membership record"}}
    for model, domain in masses.items():
        hist = hist03 if model == "FRDM2012" else hist12
        for step in (1,2):
            for kind, dz,dn in (("neutron",0,-step),("proton",-step,0)):
                parents = [(z,n,a) for z,n,a in ame26 if (z,n) in domain]
                full = [p for p in parents if (p[0]+dz,p[1]+dn) in domain]
                no_historical_stencil = [p for p in full if all((p[0]+k*dz,p[1]+k*dn) not in hist for k in (0,1))]
                no_neighbor_leakage = []
                for p in full:
                    stencil = {(p[0]+k*dz, p[1]+k*dn) for k in (0,1)}
                    leakage_neighborhood = set(stencil)
                    for x,y in stencil:
                        leakage_neighborhood.update(((x-1,y),(x+1,y),(x,y-1),(x,y+1)))
                    if not (leakage_neighborhood & hist):
                        no_neighbor_leakage.append(p)
                out["candidate_observables"][f"{model}_S{step}{kind[0]}"] = {
                    "evaluated_parents_in_model_table":len(parents),
                    "complete_model_stencils":len(full),
                    "complete_stencils_with_both_keys_absent_from_historical_evaluation":len(no_historical_stencil),
                    "complete_stencils_with_stencil_and_adjacent_nuclides_absent_from_historical_evaluation":len(no_neighbor_leakage),
                    "note":"historical absence is not proof of no indirect fit use; exact training list unavailable"}
        # v2B requires all four immediate complete-mask neighbors and at least 2 cells to model-table edge.
        common = set(frdm) & set(hfb)
        geometry = []
        for z,n,a in ame26:
            if (z,n) not in common: continue
            neighbors = ((z-1,n),(z+1,n),(z,n-1),(z,n+1))
            if all(p in common for p in neighbors):
                d = min(z-min(x for x,y in common), max(x for x,y in common)-z,
                        n-min(y for x,y in common), max(y for x,y in common)-n)
                if d >= 2: geometry.append((z,n,a))
        out.setdefault("v2B_geometry_candidate_centers",len(geometry))
    # Duplicated historical AME editions show why present-day table membership is not model-independent.
    out["ame2026_historical_overlap"] = {
        "FRDM2012_proxy_AME2003":sum((z,n) in hist03 for z,n,a in ame26),
        "HFB24_proxy_AME2012":sum((z,n) in hist12 for z,n,a in ame26),
        "ame2026_rows_absent_from_both_historical_sets":sum((z,n) not in hist03 and (z,n) not in hist12 for z,n,a in ame26)}
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT/"r01_v2_coverage.json").write_text(json.dumps(out,indent=2,sort_keys=True)+"\n")
    return out


if __name__ == "__main__":
    print(json.dumps(run(),indent=2,sort_keys=True))
