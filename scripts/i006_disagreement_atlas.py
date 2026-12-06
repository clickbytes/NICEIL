#!/usr/bin/env python3
"""Build the I006 descriptive FRDM2012/HFB-24 common-domain atlas.

Source tables are read from ignored external/reference_data and pointwise output is
written only under ignored research/outputs/i006.
"""
import csv
import hashlib
import json
from collections import Counter, deque
from decimal import Decimal
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "external/reference_data/model_audits/i003"
OUT = ROOT / "research/outputs/i006"
EXPECTED = {
    "frdm2012.json": "35e8582edb40e04af16e31c5f71bb7167b0f74ed45fb8d041ec0faf81d0fc8e9",
    "hfb24-dat": "23ced4dcf37a9ba7a06130dce16f9148a17e4591118857c6779e3ff06a76f63e",
}
ME_N, ME_H = Decimal("8071.31807"), Decimal("7288.97108")
MAGIC = (2, 8, 20, 28, 50, 82, 126)
THRESHOLDS = (Decimal("500"), Decimal("1000"), Decimal("2000"))


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def sep(masses, z, n, dz, dn, const):
    """Positive separation energy in keV, or None for any missing stencil mass."""
    parent, daughter = masses.get((z, n)), masses.get((z + dz, n + dn))
    if parent is None or daughter is None:
        return None
    return daughter + const - parent


def sign_class(a, b):
    if a is None or b is None:
        return "unavailable"
    if a > 0 and b > 0:
        return "both_positive"
    if a > 0:
        return "FRDM_only_positive"
    if b > 0:
        return "HFB_only_positive"
    return "both_nonpositive"


def parity(z, n):
    return ("even" if z % 2 == 0 else "odd") + "-" + ("even" if n % 2 == 0 else "odd")


def magic_distance(x):
    return min(abs(x - m) for m in MAGIC)


def mirror_binding_delta(delta_me_keV, tz, me_h_keV=Decimal("7288.97108"),
                         me_n_keV=Decimal("8071.31807")):
    """B(Z,N)-B(N,Z) for atomic masses, using Tz=(N-Z)/2 and ΔME in same order."""
    if delta_me_keV is None or tz is None:
        return None
    return -2 * Decimal(tz) * (Decimal(me_h_keV) - Decimal(me_n_keV)) - Decimal(delta_me_keV)


def asymmetry_bin(value):
    if value is None:
        return "undefined"
    lo = max(0, min(19, int((value + 1) * 10)))
    return "[%0.1f,%0.1f%s" % (-1 + lo / 10, -1 + (lo + 1) / 10,
                                "]" if lo == 19 else ")")


def distance_map(domain, complete):
    """Grid Manhattan distance to a non-complete point; boundary beyond domain is missing."""
    z0 = min(z for z, _ in domain); z1 = max(z for z, _ in domain)
    n0 = min(n for _, n in domain); n1 = max(n for _, n in domain)
    missing = ({(z, n) for z in range(z0, z1 + 1) for n in range(n0, n1 + 1)
               if (z, n) not in complete} |
               {(z, n) for z in range(z0-1, z1+2) for n in range(n0-1, n1+2)
                if z in (z0-1, z1+1) or n in (n0-1, n1+1)})
    dist = {p: 0 for p in missing}
    queue = deque(missing)
    while queue:
        z, n = queue.popleft()
        for q in ((z - 1, n), (z + 1, n), (z, n - 1), (z, n + 1)):
            if z0-1 <= q[0] <= z1+1 and n0-1 <= q[1] <= n1+1 and q not in dist:
                dist[q] = dist[(z, n)] + 1
                queue.append(q)
    return {p: dist.get(p, 0) for p in domain}


def load():
    fp, hp = DATA / "frdm2012.json", DATA / "hfb24-dat"
    for path in (fp, hp):
        if not path.exists():
            raise FileNotFoundError("Missing ignored source snapshot: " + str(path))
        if sha256(path) != EXPECTED[path.name]:
            raise ValueError("Source hash mismatch: " + path.name)
    fraw = json.loads(fp.read_text(), parse_float=Decimal)
    f = {}
    for r in fraw["rows"]:
        z, n = int(r[0]), int(r[1])
        if r[3] is not None:
            f[z, n] = {"me": Decimal(str(r[3])), "beta2": r[7], "beta4": r[8],
                       "e_shell": r[9], "source": "FRDM2012"}
    h, hsn, hsp = {}, {}, {}
    for line in hp.read_text().splitlines()[3:]:
        if not line.strip():
            continue
        v = line.split()
        z, a = int(v[0]), int(v[1]); n = a-z
        if v[9] != "999.99":
            h[z, n] = {"me": Decimal(v[9]) * 1000, "beta2": Decimal(v[2]),
                       "beta4": Decimal(v[3]), "Edef": Decimal(v[5]), "source": "HFB-24"}
        if v[6] != "999.99": hsn[z, n] = Decimal(v[6]) * 1000
        if v[7] != "999.99": hsp[z, n] = Decimal(v[7]) * 1000
    return fp, hp, f, h, hsn, hsp


def fnum(x):
    return "" if x is None else format(x, "f")


def run():
    fp, hp, f, h, hsn, hsp = load()
    domain = f.keys() & h.keys()
    fm, hm = ({p: r["me"] for p, r in model.items()} for model in (f, h))
    complete2 = {p for p in domain if all((p[0] + dz, p[1] + dn) in domain
                   for dz, dn in ((0, -2), (-2, 0)))}
    edge_dist = distance_map(domain, complete2)
    bounds = {}
    for name, masses in (("FRDM2012", f), ("HFB-24", h)):
        bounds[name] = (min(z for z, _ in masses), max(z for z, _ in masses),
                        min(n for _, n in masses), max(n for _, n in masses))
    rows = []
    for z, n in sorted(domain):
        a = z + n
        sf = {"S1n": sep(fm, z, n, 0, -1, ME_N),
              "S1p": sep(fm, z, n, -1, 0, ME_H),
              "S2n": sep(fm, z, n, 0, -2, 2*ME_N),
              "S2p": sep(fm, z, n, -2, 0, 2*ME_H)}
        sh = {"S1n": hsn.get((z, n)), "S1p": hsp.get((z, n)),
              "S2n": sep(hm, z, n, 0, -2, 2*ME_N),
              "S2p": sep(hm, z, n, -2, 0, 2*ME_H)}
        # HFB source table supplies S1n/S1p directly; derived values are used for both models
        # only where full mass stencils exist, preserving a common formula.
        for key, (dz, dn, c) in {"S1n": (0,-1,ME_N), "S1p": (-1,0,ME_H),
                                  "S2n": (0,-2,2*ME_N), "S2p": (-2,0,2*ME_H)}.items():
            sh[key] = sep(hm, z, n, dz, dn, c)
        row = {"Z": z, "N": n, "A": a, "asymmetry_N_minus_Z_over_A":
               fnum(Decimal(n-z)/a if a else None), "parity": parity(z,n),
               "magic_distance_Z": magic_distance(z), "magic_distance_N": magic_distance(n),
               "N184_flag": n == 184, "asymmetry_bin": asymmetry_bin(Decimal(n-z)/a if a else None),
               "complete_common_S2_stencil": (z,n) in complete2,
               "completeness_edge_manhattan_distance": edge_dist[(z,n)]}
        for name, b in bounds.items():
            row[name + "_table_edge_distance"] = min(z-b[0], b[1]-z, n-b[2], b[3]-n)
        for key in ("S1n", "S1p", "S2n", "S2p"):
            x, y = sf[key], sh[key]
            row["FRDM_"+key+"_keV"] = fnum(x); row["HFB24_"+key+"_keV"] = fnum(y)
            row["delta_FRDM_minus_HFB_"+key+"_keV"] = fnum(x-y if x is not None and y is not None else None)
            row[key+"_direction"] = sign_class(x,y)
            row[key+"_complete_both"] = x is not None and y is not None
        row["joint_S2_direction"] = sign_class(
            min(sf["S2n"], sf["S2p"]) if sf["S2n"] is not None and sf["S2p"] is not None else None,
            min(sh["S2n"], sh["S2p"]) if sh["S2n"] is not None and sh["S2p"] is not None else None)
        for model, records in (("FRDM2012", f), ("HFB24", h)):
            r = records[(z,n)]
            for k in ("beta2", "beta4", "e_shell", "Edef"):
                row[model+"_"+k] = "" if r.get(k) is None else str(r[k])
        row["Coulomb_descriptor"] = "not_available_in_source_tables"
        rows.append(row)

    # Aggregate only; all complete points, including agreements, remain in denominators.
    summary = {"input_sha256": {fp.name: sha256(fp), hp.name: sha256(hp)},
               "domain_points": len(domain), "complete_common_two_particle_stencil": len(complete2),
               "threshold_sensitivity": {}, "cross_tabs": {}, "near_magic_N184": {},
               "field_semantics": {"FRDM_e_shell": "source shell-plus-pairing correction, MeV",
                                   "HFB_Edef": "HFB deformation energy, MeV; not equivalent to FRDM e_shell",
                                   "Coulomb": "no comparable Coulomb descriptor in either source table"}}
    summary["separation_disagreement"] = {}
    for key in ("S1n", "S1p", "S2n", "S2p"):
        eligible = [r for r in rows if r[key+"_complete_both"]]
        disagreements = [r for r in eligible if r[key+"_direction"] in
                         ("FRDM_only_positive", "HFB_only_positive")]
        summary["separation_disagreement"][key] = {
            "complete_common_control_points": len(eligible),
            "disagreeing_signs": len(disagreements),
            "fraction": len(disagreements)/len(eligible) if eligible else None,
            "directions": dict(Counter(r[key+"_direction"] for r in eligible))}
    joint = [r for r in rows if r["joint_S2_direction"] != "unavailable"]
    summary["joint_two_particle_mask"] = {
        "complete_common_control_points": len(joint),
        "disagreement": sum(r["joint_S2_direction"] in ("FRDM_only_positive", "HFB_only_positive") for r in joint),
        "directions": dict(Counter(r["joint_S2_direction"] for r in joint))}
    one_complete = [r for r in rows if all(r[k+"_complete_both"] for k in ("S1n","S1p"))]
    summary["joint_single_particle_mask"] = {
        "complete_common_control_points":len(one_complete),
        "disagreement":sum(r["S1n_direction"] != "unavailable" and
                           ((Decimal(r["FRDM_S1n_keV"]) > 0 and Decimal(r["FRDM_S1p_keV"]) > 0) !=
                            (Decimal(r["HFB24_S1n_keV"]) > 0 and Decimal(r["HFB24_S1p_keV"]) > 0))
                           for r in one_complete)}
    for threshold in THRESHOLDS:
        for key in ("S1n", "S1p", "S2n", "S2p"):
            eligible = [r for r in rows if r[key+"_complete_both"]]
            near = [r for r in eligible if any(abs(Decimal(r[prefix+"_"+key+"_keV"])) <= threshold
                                                for prefix in ("FRDM", "HFB24"))]
            summary["threshold_sensitivity"].setdefault(str(threshold), {})[key] = {
                "complete_both": len(eligible), "at_least_one_model_near_zero": len(near),
                "fraction": len(near)/len(eligible) if eligible else None}
    # Keep every preregistered asymmetry bin, including bins with no nuclei.
    for lo in range(20):
        key = "[%0.1f,%0.1f%s" % (-1+lo/10, -1+(lo+1)/10, "]" if lo == 19 else ")")
        summary["cross_tabs"].setdefault("asymmetry_bin", {}).setdefault(
            key, {"domain":0,"complete":0,"disagreement":0})
    for feat in ("parity", "asymmetry_bin", "joint_S2_direction", "completeness_edge_manhattan_distance",
                 "FRDM2012_table_edge_distance", "HFB-24_table_edge_distance",
                 "magic_distance_Z", "magic_distance_N"):
        groups = {}
        for r in rows:
            k = str(r[feat]); g = groups.setdefault(k, {"domain":0,"complete":0,"disagreement":0})
            g["domain"] += 1
            if r["joint_S2_direction"] != "unavailable":
                g["complete"] += 1
                g["disagreement"] += r["joint_S2_direction"] in ("FRDM_only_positive","HFB_only_positive")
        if feat == "asymmetry_bin":
            summary["cross_tabs"][feat].update(groups)
        else:
            summary["cross_tabs"][feat] = groups
    # Descriptive margin/deformation bins. They do not model or explain causation.
    for feature, edges in (("FRDM_S2_margin_keV", (-2000,0,500,1000,2000,5000,10000,20000)),
                           ("HFB24_S2_margin_keV", (-2000,0,500,1000,2000,5000,10000,20000)),
                           ("FRDM2012_beta2", (-1,-.4,-.2,0,.2,.4,1)),
                           ("HFB24_beta2", (-1,-.4,-.2,0,.2,.4,1)),
                           ("FRDM2012_beta4", (-1,-.4,-.2,0,.2,.4,1)),
                           ("HFB24_beta4", (-1,-.4,-.2,0,.2,.4,1)),
                           ("HFB24_Edef", (-20,-5,-1,0,1,5,20))):
        groups = {}
        for r in rows:
            if feature.endswith("margin_keV"):
                key = "FRDM" if feature.startswith("FRDM") else "HFB24"
                ss = [r[key+"_S2n_keV"], r[key+"_S2p_keV"]]
                if "" in ss: continue
                value = min(float(x) for x in ss)
            else:
                raw = r[feature]
                if raw == "": continue
                value = float(raw)
            i = next((i for i in range(len(edges)-1) if edges[i] <= value < edges[i+1]), None)
            label = "<%s" % edges[0] if value < edges[0] else (">=%s" % edges[-1] if i is None else
                    "[%s,%s%s" % (edges[i], edges[i+1], "]" if i == len(edges)-2 else ")"))
            g = groups.setdefault(label, {"n":0,"joint_disagreement":0})
            g["n"] += 1
            g["joint_disagreement"] += r["joint_S2_direction"] in ("FRDM_only_positive","HFB_only_positive")
        summary["cross_tabs"][feature] = groups
    for model_key, prefix in (("FRDM2012", "FRDM"), ("HFB24", "HFB24")):
        for observable in ("S1n", "S1p", "S2n", "S2p"):
            feature = prefix + "_" + observable + "_margin_keV"
            edges = (-5000, -2000, -1000, -500, 0, 500, 1000, 2000, 5000, 10000)
            groups = {}
            for r in rows:
                raw = r[prefix + "_" + observable + "_keV"]
                if raw == "":
                    continue
                value = float(raw)
                i = next((i for i in range(len(edges)-1) if edges[i] <= value < edges[i+1]), None)
                label = "<%s" % edges[0] if value < edges[0] else (">=%s" % edges[-1] if i is None else
                        "[%s,%s%s" % (edges[i], edges[i+1], "]" if i == len(edges)-2 else ")"))
                g = groups.setdefault(label, {"n":0,"sign_disagreement":0})
                g["n"] += 1
                g["sign_disagreement"] += r[observable+"_direction"] in ("FRDM_only_positive","HFB_only_positive")
            summary["cross_tabs"][feature] = groups
    for n in (184,):
        vals = [r for r in rows if r["N"] == n]
        summary["near_magic_N184"][str(n)] = {"domain":len(vals),
            "complete":sum(r["joint_S2_direction"] != "unavailable" for r in vals),
            "disagree":sum(r["joint_S2_direction"] in ("FRDM_only_positive","HFB_only_positive") for r in vals),
            "interpretation":"predicted possibility only; not an established closure"}
    OUT.mkdir(parents=True, exist_ok=True)
    csv_path = OUT / "pointwise_atlas.csv"
    with csv_path.open("w", newline="") as fcsv:
        w = csv.DictWriter(fcsv, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    (OUT/"summary.json").write_text(json.dumps(summary, indent=2, sort_keys=True)+"\n")
    return summary, csv_path


if __name__ == "__main__":
    s, p = run()
    print(json.dumps({"domain_points":s["domain_points"],
                      "complete_common_two_particle_stencil":s["complete_common_two_particle_stencil"],
                      "pointwise_output":str(p), "summary":str(OUT/"summary.json")}, indent=2))
