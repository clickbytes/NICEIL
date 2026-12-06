#!/usr/bin/env python3
"""Reproduce the exact E00 grid counts in NICEIL_BASELINE.md."""
import hashlib
import json
import platform
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "research" / "outputs" / "e00_reproduction.json"


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def binding(z, n, lam=1.0):
    z, n = np.asarray(z, dtype=float), np.asarray(n, dtype=float)
    a = z + n
    safe = np.where(a > 0, a, 1.)
    pair = np.where((z % 2 == 0) & (n % 2 == 0), 12 / np.sqrt(safe),
                    np.where((z % 2 == 1) & (n % 2 == 1), -12 / np.sqrt(safe), 0.))
    b = (15.75 * safe - 17.8 * safe ** (2 / 3)
         - lam * 0.711 * z * (z - 1) / safe ** (1 / 3)
         - 23.7 * (n - z) ** 2 / safe + pair)
    return np.where((a > 0) & (z >= 0) & (n >= 0), b, np.nan)


def scan(zmax, nmax, lam):
    z, n = np.meshgrid(np.arange(2, zmax + 1), np.arange(2, nmax + 1), indexing="ij")
    b = binding(z, n, lam)
    separation = np.minimum.reduce([
        b - binding(z, n - 1, lam), b - binding(z - 1, n, lam),
        b - binding(z, n - 2, lam), b - binding(z - 2, n, lam),
    ])
    mask = (b > 0) & (separation > 1e-9)
    a = z + n
    fissility = lam * .711 * z * (z - 1) / (2 * 17.8 * a)
    screened = mask & (fissility < 1)

    def describe(selection):
        return {
            "count": int(selection.sum()),
            "max_z": int(z[selection].max()) if selection.any() else None,
            "max_n": int(n[selection].max()) if selection.any() else None,
            "touch_z_max": bool(selection[-1, :].any()),
            "touch_n_max": bool(selection[:, -1].any()),
            "count_Z2_120": int((selection & (z <= 120)).sum()),
        }

    return {
        "shape": list(mask.shape),
        "combinations": int(mask.size),
        "separation": describe(mask),
        "fissility_screen": describe(screened),
    }


def main():
    output = {}
    for zmax, nmax in [(120, 400), (200, 400), (250, 1000), (350, 1500)]:
        output[f"Z2-{zmax}_N2-{nmax}"] = scan(zmax, nmax, 1.)
    for lam in [0., .25, .5, .75, 1.]:
        output[f"lambda={lam}"] = scan(250, 250, lam)
    z, n = np.meshgrid(np.arange(2, 251), np.arange(2, 251), indexing="ij")
    output["lambda0_mirror_max_abs_MeV"] = float(
        np.max(np.abs(binding(z, n, 0.) - binding(n, z, 0.)))
    )
    expected = {
        "Z2-120_N2-400": (47481, 7040, 7040, 120, 282, True, False),
        "Z2-200_N2-400": (79401, 13992, 10226, 169, 400, False, True),
        "Z2-250_N2-1000": (248751, 19922, 10264, 173, 424, False, False),
        "Z2-350_N2-1500": (523151, 22198, 10264, 173, 424, False, False),
        "lambda=0.0": (62001, 31995, 31995, 250, 250, True, True),
        "lambda=0.25": (62001, 23440, 23440, 250, 250, True, True),
        "lambda=0.5": (62001, 15655, 15655, 214, 250, False, True),
        "lambda=0.75": (62001, 11051, 10901, 167, 250, False, True),
        "lambda=1.0": (62001, 8037, 7705, 140, 250, False, True),
    }
    baseline_checks = {}
    for label, (grid, separation_count, screen_count, max_z, max_n, edge_z, edge_n) in expected.items():
        result = output[label]
        observed = (result["combinations"], result["separation"]["count"],
                    result["fissility_screen"]["count"], result["fissility_screen"]["max_z"],
                    result["fissility_screen"]["max_n"], result["fissility_screen"]["touch_z_max"],
                    result["fissility_screen"]["touch_n_max"])
        baseline_checks[label] = observed == (grid, separation_count, screen_count,
                                               max_z, max_n, edge_z, edge_n)
    baseline_checks["lambda0_mirror_symmetry_exact"] = output["lambda0_mirror_max_abs_MeV"] == 0.0
    summary = {
        "run_status": "completed",
        "scope": "E00 didactic SEMF demonstration; not a physical-boundary validation",
        "command": "python3 scripts/e00_reproduce.py",
        "python": platform.python_version(),
        "numpy": np.__version__,
        "float_dtype": "float64",
        "script_sha256": sha256(Path(__file__)),
        "baseline_result_match": baseline_checks,
        "results": output,
    }
    summary["all_recorded_comparisons_match"] = all(summary["baseline_result_match"].values())
    if not summary["all_recorded_comparisons_match"]:
        raise SystemExit("E00 reproduction differs from the recorded baseline; see checks in code")
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    if OUTPUT.exists():
        raise SystemExit(f"refusing to overwrite existing output: {OUTPUT}")
    OUTPUT.write_text(json.dumps(summary, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    summary["output_sha256"] = sha256(OUTPUT)
    print(json.dumps({
        "status": summary["run_status"],
        "python": summary["python"],
        "numpy": summary["numpy"],
        "all_recorded_comparisons_match": summary["all_recorded_comparisons_match"],
        "output_sha256": summary["output_sha256"],
        "output": str(OUTPUT.relative_to(ROOT)),
    }, sort_keys=True))


if __name__ == "__main__":
    main()
