#!/usr/bin/env python3
"""Render the descriptive I005 landscape from the locally archived model tables."""
import json

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import TwoSlopeNorm

from audit_i004 import ROOT, digest, stencil
from describe_r01 import ME_H, ME_N, load_models

OUTPUT = ROOT / "research/outputs/i005"


def margin(masses, z, n):
    parent = masses[z, n]
    return float(min(masses[z, n - 2] + 2 * ME_N - parent,
                     masses[z - 2, n] + 2 * ME_H - parent)) / 1000


def main():
    frdm, hfb, masses_f, masses_h = load_models()
    reference = json.loads((OUTPUT / "descriptive.json").read_text())
    if {p.name: digest(p) for p in (frdm, hfb)} != reference["input_sha256"]:
        raise SystemExit("Model tables differ from I005")
    domain = masses_f.keys() & masses_h.keys()
    keys = sorted(key for key in domain if stencil(key, 2) <= domain)
    z, n = np.asarray(keys).T
    f = np.array([margin(masses_f, *key) for key in keys])
    h = np.array([margin(masses_h, *key) for key in keys])
    different = (f > 0) != (h > 0)
    expected = next(row for row in reference["comparison"]
                    if row["max_z_n"] is None and row["step"] == 2)
    if (len(keys), int(different.sum())) != (expected["complete"], expected["model_disagreement"]):
        raise SystemExit("Plotted counts differ from I005")

    fig = plt.figure(figsize=(12, 5), facecolor="#f4f7fb", layout="constrained")
    fig.suptitle("NICEIL  /  Nuclear separation landscape", fontsize=18, weight="bold")
    surface = fig.add_subplot(1, 2, 1, projection="3d")
    points = surface.scatter(n, z, f, c=f, s=4, cmap="RdBu", depthshade=False,
                             norm=TwoSlopeNorm(vcenter=0, vmin=f.min(), vmax=f.max()))
    surface.plot([n.min(), n.max(), n.max(), n.min(), n.min()],
                 [z.min(), z.min(), z.max(), z.max(), z.min()], [0]*5,
                 color="#475569", lw=1, ls="--")
    surface.set(xlabel="Neutrons N", ylabel="Protons Z", title="FRDM2012 separation margin")
    surface.view_init(elev=27, azim=-63)
    fig.colorbar(points, ax=surface, shrink=.65, pad=.02, label="min(S₂n, S₂p) [MeV]")

    grid = fig.add_subplot(1, 2, 2, facecolor="#ffffff")
    grid.scatter(n[~different], z[~different], s=3, color="#a9b8cb", marker="s",
                 linewidths=0, label="Models agree")
    for selected, label, color in [(different & (f > 0), "FRDM2012 positive only", "#007c91"),
                                   (different & (h > 0), "HFB-24 positive only", "#bc430e")]:
        grid.scatter(n[selected], z[selected], s=13, color=color, marker="s",
                     linewidths=0, label=label)
    grid.set(xlabel="Neutrons N", ylabel="Protons Z",
             title=f"Mask disagreement · {different.sum():,} of {len(keys):,} points")
    grid.set_aspect("equal", adjustable="box")
    grid.legend(loc="upper left", fontsize=8)
    grid.spines[["top", "right"]].set_visible(False)
    fig.savefig(OUTPUT / "separation-landscape.png", dpi=160)
    plt.close(fig)


if __name__ == "__main__":
    main()
