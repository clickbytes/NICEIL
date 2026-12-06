#!/usr/bin/env python3
"""Frozen E02 fixed-coefficient SEMF benchmark; emits aggregate scores only."""
import hashlib
import json
import math
import statistics
from pathlib import Path

DATA = Path("external/reference_data/normalized/ame2026.jsonl")
ME_H, ME_N, U = 7.28897108, 8.07131807, 931.49410372
COEFF = (15.75, 17.8, 0.711, 23.7, 12.0)


def split(z):
    n = int(hashlib.sha256(f"NICEIL-E02-v1|{z}".encode()).hexdigest(), 16) % 10
    return "train" if n <= 5 else "validation" if n <= 7 else "test"


def binding(z, n):
    a = z + n
    av, ass, ac, aa, ap = COEFF
    pair = ap / math.sqrt(a) if z % 2 == 0 and n % 2 == 0 else (-ap / math.sqrt(a) if z % 2 and n % 2 else 0.0)
    return av*a - ass*a**(2/3) - ac*z*(z-1)/a**(1/3) - aa*(n-z)**2/a + pair


def summarize(rows, key):
    es = [r[key] - r["target"] for r in rows]
    ae = sorted(abs(x) for x in es)
    return {"n": len(es), "MAE_MeV": statistics.fmean(abs(x) for x in es),
            "RMSE_MeV": math.sqrt(statistics.fmean(x*x for x in es)),
            "mean_signed_error_MeV": statistics.fmean(es),
            "median_absolute_error_MeV": statistics.median(ae),
            "p90_absolute_error_MeV": ae[math.ceil(.9*len(ae))-1]}


def main():
    rows = []
    for line in DATA.open():
        r = json.loads(line)
        z, n = r["Z"], r["N"]
        me = r["mass_excess_keV"]
        if z < 2 or n < 2 or me["status"] != "numeric" or r["mass_excess_source_status"] != "unmarked_evaluated":
            continue
        b = binding(z, n)
        target = me["value"] / 1000.0
        pred = z*ME_H + n*ME_N - b - (z+n)*U
        rows.append({"Z": z, "N": n, "A": z+n, "split": split(z), "target": target,
                     "pred": pred, "unc_MeV": r["mass_excess_unc_keV"]["value"]/1000.0,
                     "parity": "even-even" if z%2==0 and n%2==0 else "other",
                     "neutron_richness": n-z})
    train = [r for r in rows if r["split"] == "train"]
    mean = statistics.fmean(r["target"] for r in train)
    for r in rows:
        r["constant"] = mean
    out = {"protocol": "E02/E02_atomic_mass_conversion_v1.1", "source": str(DATA),
           "n_total": len(rows), "split_counts": {s: sum(r["split"] == s for r in rows) for s in ("train", "validation", "test")},
           "primary": {}, "constant_baseline": {}, "strata": {},
           "notes": ["AME evaluated table diagnostic; not independent raw-experiment validation.",
                     "No fitting, tuning, estimates, or NUBASE features.",
                     "Electron binding-energy difference is omitted under frozen atomic-mass convention."]}
    for s in ("train", "validation", "test"):
        group = [r for r in rows if r["split"] == s]
        out["primary"][s] = summarize(group, "pred")
        out["constant_baseline"][s] = summarize(group, "constant")
    test = [r for r in rows if r["split"] == "test"]
    for name, pred in (("A", lambda r: str((r["A"]//20)*20)),
                       ("parity", lambda r: r["parity"]),
                       ("neutron_richness", lambda r: str((r["neutron_richness"]//10)*10))):
        out["strata"][name] = {k: summarize(v, "pred") for k, v in _group(test, pred).items()}
    out["negative_control_note"] = "The preregistered shuffled-label check is not identifiable for the fixed, non-fitted primary predictor; a permutation leaves a target-independent predictor unchanged. Constant train-mean baseline is reported instead. No shuffle result is claimed."
    out["inputs"] = {"sha256": hashlib.sha256(DATA.read_bytes()).hexdigest(), "bytes": DATA.stat().st_size}
    print(json.dumps(out, indent=2, sort_keys=True))


def _group(rows, f):
    result = {}
    for row in rows:
        result.setdefault(f(row), []).append(row)
    return result


if __name__ == "__main__":
    main()
