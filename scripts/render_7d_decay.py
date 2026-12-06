#!/usr/bin/env python3
"""Render the seven-domain NCE-SIM C-14 decay demonstration."""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

HALF_LIFE_YEARS = 5730
OUTPUT = Path(__file__).resolve().parents[1] / "research/outputs/seven-domain-carbon-decay.png"


def main():
    time = np.linspace(0, 4 * HALF_LIFE_YEARS, 401)
    carbon = 100 * np.exp2(-time / HALF_LIFE_YEARS)
    nitrogen = 100 - carbon
    fig, axes = plt.subplots(7, 1, sharex=True, figsize=(11, 9.5),
                             gridspec_kw={"height_ratios": [1, 1, 1, 2.4, .8, .8, .8]},
                             layout="constrained", facecolor="#f4f7fb")
    fig.suptitle("NICEIL  /  Carbon-14 decay across seven domains",
                 fontsize=17, weight="bold")
    colors = ("#146c94", "#b34919")
    for ax, label, first, second in zip(
            axes[:3], ("D1  Proton count", "D2  Neutron count", "D3  Nuclear identity"),
            ("6 protons", "8 neutrons", "¹⁴C"), ("7 protons", "7 neutrons", "¹⁴N")):
        ax.stackplot(time, carbon / 100, nitrogen / 100, colors=colors)
        ax.text(time[-1] * .06, .20, first, color="white", weight="bold")
        ax.text(time[-1] * .70, .83, second, color="white", weight="bold")
        ax.set_ylim(0, 1)
        ax.set_yticks([])
        ax.set_ylabel(label, rotation=0, ha="right", va="center")
    axes[3].plot(time, carbon, color=colors[0], lw=2.4, label="¹⁴C remaining")
    axes[3].plot(time, nitrogen, color=colors[1], lw=2.4, label="¹⁴N produced")
    axes[3].set(ylim=(0, 100), ylabel="D4  Population (%)")
    axes[3].yaxis.label.set(rotation=0, ha="right", va="center")
    axes[3].legend(loc="upper center", ncols=2, frameon=False, fontsize=9)
    for ax, label, note in zip(
            axes[4:], ("D5  Electronic state", "D6  Thermodynamics", "D7  External interactions"),
            ("Electron configuration and charge evolution unspecified",
             "Temperature and pressure unspecified",
             "Isolated sample scenario · spontaneous decay")):
        ax.set_facecolor("#e8eef6")
        ax.set_yticks([])
        ax.set_ylabel(label, rotation=0, ha="right", va="center")
        ax.text(.02, .5, note, transform=ax.transAxes, va="center", color="#334155")
    ticks = np.arange(5) * HALF_LIFE_YEARS
    for ax in axes:
        ax.set_xlim(time[0], time[-1])
        for tick in ticks[1:-1]:
            ax.axvline(tick, lw=.7, color="#64748b", alpha=.5)
        ax.spines[["top", "right", "left"]].set_visible(False)
    axes[-1].set_xticks(ticks, [f"{tick:,}" for tick in ticks])
    axes[-1].set_xlabel("Elapsed time (years) · nominal half-life 5,730 years")
    fig.savefig(OUTPUT, dpi=160)
    plt.close(fig)


if __name__ == "__main__":
    main()
