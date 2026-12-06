#!/usr/bin/env python3
"""Compare model masks on shared, explicitly bounded domains."""
import json
from decimal import Decimal

from audit_i004 import DATA, digest, stencil

ME_N = Decimal("8071.31807")
ME_H = Decimal("7288.97108")


def load_models():
    directory = DATA / "model_audits/i003"
    frdm = directory / "frdm2012.json"
    hfb = directory / "hfb24-dat"
    raw = json.loads(frdm.read_text(), parse_float=Decimal)
    masses_f = {(r[0], r[1]): Decimal(r[3]) for r in raw["rows"] if r[3] is not None}
    masses_h = {}
    for line in hfb.read_text().splitlines()[3:]:
        if line.strip():
            fields = line.split()
            z, a = map(int, fields[:2])
            if fields[9] != "999.99":
                masses_h[z, a-z] = Decimal(fields[9]) * 1000

    return frdm, hfb, masses_f, masses_h


def main():
    frdm, hfb, masses_f, masses_h = load_models()
    common = masses_f.keys() & masses_h.keys()
    summary = []
    for bounds in [None, (110, 110), (100, 110), (110, 100)]:
        domain = {k for k in common if bounds is None or
                  (k[0] <= bounds[0] and k[1] <= bounds[1])}
        for step in (1, 2):
            complete = {k for k in domain if stencil(k, step) <= domain}
            interior = {k for k in complete if all((k[0]+dz, k[1]+dn) in complete
                        for dz, dn in [(1, 0), (-1, 0), (0, 1), (0, -1)])}
            reflected = {k for k in complete if k[::-1] in complete}
            masks = {}
            row = {"max_z_n": bounds, "step": step, "common_mass_keys": len(domain),
                   "complete": len(complete), "reflection_denominator": len(reflected)}
            for name, masses in [("FRDM2012", masses_f), ("HFB24", masses_h)]:
                sn = {k for k in complete if masses[k[0], k[1]-step] + step*ME_N > masses[k]}
                sp = {k for k in complete if masses[k[0]-step, k[1]] + step*ME_H > masses[k]}
                bound = sn & sp
                masks[name] = bound
                row[name] = {"neutron_positive": len(sn), "proton_positive": len(sp),
                             "both_positive": len(bound), "bound_on_domain_edge": len(bound-interior),
                             "reflection_disagreement": sum((k in bound) != (k[::-1] in bound)
                                                            for k in reflected)}
            disagreement = masks["FRDM2012"] ^ masks["HFB24"]
            row["model_disagreement"] = len(disagreement)
            row["model_disagreement_at_domain_edge"] = len(disagreement-interior)
            summary.append(row)
    print(json.dumps({"input_sha256": {p.name: digest(p) for p in (frdm, hfb)},
                      "mass_excess_unit": "keV", "source_constants": "AME2026 neutron and H-1",
                      "comparison": summary}, indent=2))


if __name__ == "__main__":
    main()
