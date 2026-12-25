"""Figure 1 of the paper: exact and simulated values of the Pickands constant."""
import csv
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy.special import gamma

HERE = Path(__file__).resolve().parent
BLUE, ORANGE, AQUA, INK, MUTED = "#2a78d6", "#eb6834", "#1baf7a", "#191919", "#666666"
plt.rcParams.update({"font.size": 10, "mathtext.fontset": "cm", "font.family": "serif",
                     "font.serif": ["Latin Modern Roman", "cmr10", "DejaVu Serif"], "axes.formatter.use_mathtext": True,
                     "axes.spines.top": False, "axes.spines.right": False, "pdf.fonttype": 42,
                     "axes.edgecolor": MUTED, "text.color": INK})
with (HERE / "dieker_yakir.csv").open(encoding="utf-8", newline="") as file:
    rows = list(csv.DictReader(file))
number = lambda key: np.array([float(r[key]) if r[key] else np.nan for r in rows])
alpha, dy, low, high = map(number, ("alpha", "estimate", "lower", "upper"))
KAPPA = 0.291  # simulated, see kappa.py
ENDS = ([1, 2], [1, np.pi ** -.5])


def draw(ax, x, ends=8, marks=4):
    ax.plot(x, 1 / gamma(1 / x), color=ORANGE, lw=1.6, ls=(0, (4, 2)), label=r"$1/\Gamma(1/\alpha)$ (disproved)")
    inside = ~np.isnan(low)
    ax.errorbar(alpha[inside], dy[inside], [(dy - low)[inside], (high - dy)[inside]], fmt="o", color=INK,
                ms=marks - .6, elinewidth=.9, capsize=1.8, label="Simulation, with interval")
    ax.plot(alpha[alpha < 1], dy[alpha < 1], "o", mfc="white", mec=INK, ms=marks, label="Simulation, no interval")
    ax.plot(*ENDS, "D", color=AQUA, mec="white", ms=ends, zorder=2.5 if ends < 8 else 6, label="Exact value")
    ax.grid(axis="y", color="#e4e4e4", lw=.6)
    ax.set_axisbelow(True)
    ax.set_xlabel(r"$\alpha$")


def law_figure():
    fig, (a, b) = plt.subplots(1, 2, figsize=(7.2, 3.5), layout="constrained")
    draw(a, np.linspace(.68, 2, 300))
    a.set(ylim=(.5, 1.25), xlim=(.66, 2.04), ylabel=r"$\mathcal{H}_\alpha$")
    a.set_title("(a) Known values", loc="left", fontsize=10)
    a.annotate(r"$\mathcal{H}_1=1$", (1, 1), (1.05, 1.03))
    a.annotate(r"$\mathcal{H}_2=1/\sqrt{\pi}$", (2, .564), (1.98, .515), ha="right")
    x = 2 - np.geomspace(1e-7, .155, 400)[::-1]
    draw(b, x, ends=5.5)
    e = 2 - x
    b.plot(x, np.pi ** -.5 * (1 + e * np.log(1 / e) / 4), color=BLUE, lw=2,
           label=r"$\frac{1}{\sqrt{\pi}}+\frac{1}{4\sqrt{\pi}}(2-\alpha)\log\frac{1}{2-\alpha}$")
    b.plot(x, np.pi ** -.5 * (1 + e * np.log(1 / e) / 4 + KAPPA * e), color=BLUE, lw=2, ls=(0, (5, 2)),
           label=r"same, plus $\kappa(2-\alpha)/\sqrt{\pi}$")
    b.set(xlim=(1.843, 2.005), ylim=(.555, .655), xticks=[1.85, 1.9, 1.95, 2])
    b.set_title(r"(b) Near $\alpha=2$", loc="left", fontsize=10)
    handles = {l: h for ax in (a, b) for h, l in zip(*ax.get_legend_handles_labels())}
    fig.legend(handles.values(), handles.keys(), loc="outside lower center", ncols=3, frameon=False, fontsize=9)
    fig.savefig(HERE.parent / "paper" / "figures" / "known-values-near-2.pdf")
    fig.savefig(HERE.parent / "assets" / "known-values-near-2.png", dpi=200)


if __name__ == "__main__":
    law_figure()
