"""Draws assets/mesh-regimes.png (illustration of the README):
phase diagram of Corollary 1.5 in (epsilon, delta) and joint-limit non-commutativity of Corollary 1.8.

Usage: python mesh_regimes.py
Needs matplotlib and LaTeX.
"""
import os
import math
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

plt.rcParams.update({
    "text.usetex": True,
    "font.family": "serif",
    "text.latex.preamble": r"\usepackage[T1]{fontenc}\usepackage{lmodern,amsmath,amssymb}",
    "font.size": 10,
    "axes.labelsize": 10.2,
    "axes.titlesize": 10.6,
    "legend.fontsize": 8.4,
    "xtick.labelsize": 9.2,
    "ytick.labelsize": 9.2,
    "axes.spines.top": False,
    "axes.spines.right": False,
})

BLUE = "#1f4e8c"
ORANGE = "#c8590b"
CRIMSON = "#b83227"


def main():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.5, 4.0), dpi=220)

    # Panel (a): Log-log (epsilon, delta) phase diagram for Corollary 1.5
    eps = np.logspace(-6, math.log10(0.25), 300)
    d_crit = np.sqrt(eps)
    d_lo = np.maximum(1e-6, 0.25 * d_crit)
    d_hi = np.minimum(1.0, 4.0 * d_crit)

    ax1.fill_between(eps, 1e-6, d_crit, color=BLUE, alpha=0.11)
    ax1.fill_between(eps, d_crit, 1.0, color=ORANGE, alpha=0.10)
    ax1.fill_between(eps, d_lo, d_hi, color=BLUE, alpha=0.16,
                     label=r"Critical band $\delta = \theta\sqrt\varepsilon$ (Thm.\ 1.2(i))")
    ax1.plot(eps, d_crit, color=BLUE, lw=2.2, label=r"Critical mesh $\delta = \sqrt\varepsilon$ ($\theta = 1$)")

    # Points of mesh 1/4 (delta = 0.25) and Dieker-Yakir mesh (delta = 2^{-18})
    ax1.plot([0.05, 0.002], [0.25, 0.25], "s", color=CRIMSON, ms=5.5, zorder=5,
             label=r"Grid of mesh $1/4$ ($\delta = 0.25$, $\alpha = 1.95, 1.998$)")
    ax1.plot([0.002, 0.05, 0.15], [2 ** -18] * 3, "o", color="#111111", ms=4.5, zorder=5,
             label=r"Dieker--Yakir mesh ($\delta = 2^{-18}$)")

    ax1.text(2.2e-5, 0.14, "Intermediate grid regime\n" r"$\sim \frac{1}{2\sqrt\pi}\varepsilon\log(1/\delta)$"
             "\n" r"{\small(fixed $\delta$: $O_\delta(\varepsilon)$, no $\log$)}",
             ha="left", va="center", fontsize=8.4, color="#8a3800")
    ax1.text(0.015, 2.5e-4, "Continuous-like regime\n" r"$\sim \frac{1}{4\sqrt\pi}\varepsilon\log(1/\varepsilon)$",
             ha="center", va="center", fontsize=8.4, color=BLUE)

    ax1.set_xscale("log")
    ax1.set_yscale("log")
    ax1.set_xlim(1e-6, 0.25)
    ax1.set_ylim(1e-6, 1.0)
    ax1.set_xlabel(r"Distance to quadratic boundary $\varepsilon = 2 - \alpha$ (log scale)")
    ax1.set_ylabel(r"Lattice mesh $\delta$ (log scale)")
    ax1.set_title(r"(a) Uniform grid regimes of Corollary 1.5")
    ax1.grid(alpha=0.24, lw=0.6)
    ax1.legend(loc="lower left", frameon=True, framealpha=0.94, edgecolor="#cccccc", fontsize=7.8)

    # Panel (b): Joint-limit slope min(2p, 1) / (4*sqrt(pi)) (Corollary 1.8)
    th1 = np.linspace(0.0, 0.5, 150)
    th2 = np.linspace(0.5, 1.4, 150)
    c_cont = 1.0 / (4.0 * math.sqrt(math.pi))
    ax2.plot(th1, 2.0 * th1 * c_cont, color=ORANGE, lw=2.3,
             label=r"Grid-limited ($0 \le p \le \frac12$): $p/(2\sqrt\pi)$")
    ax2.plot(th2, np.full_like(th2, c_cont), color=BLUE, lw=2.3,
             label=r"Continuous plateau ($p \ge \frac12$): $1/(4\sqrt\pi)$")
    ax2.axvline(0.5, color="#555555", lw=0.95, ls=":")
    ax2.plot([0.0, 0.5], [0.0, c_cont], "o", color="#111111", ms=5.0, zorder=5)

    ax2.annotate(r"$\varepsilon\downarrow 0$ first ($p=0$):" "\n" r"limit $0$",
                 xy=(0.0, 0.0), xytext=(0.14, 0.025), fontsize=8.4, color="#8a3800",
                 arrowprops=dict(arrowstyle="->", color="#8a3800", lw=0.85))
    ax2.annotate(r"Transition $p = \frac12$" "\n" r"($\delta \asymp \sqrt\varepsilon$)",
                 xy=(0.5, c_cont), xytext=(0.64, 0.095), fontsize=8.4,
                 arrowprops=dict(arrowstyle="->", color="#333333", lw=0.85))
    ax2.annotate(r"$\delta\downarrow 0$ first ($p=\infty$): limit $\frac{1}{4\sqrt\pi}\approx 0.1410$",
                 xy=(1.35, c_cont), xytext=(0.56, 0.163), fontsize=8.4, color=BLUE,
                 arrowprops=dict(arrowstyle="->", color=BLUE, lw=0.85))

    ax2.set_xlim(-0.04, 1.42)
    ax2.set_ylim(-0.008, 0.185)
    ax2.set_xlabel(r"Scaling exponent $p = \lim_{\varepsilon\downarrow 0}\frac{\log(1/\delta(\varepsilon))}{\log(1/\varepsilon)}$")
    ax2.set_ylabel(r"$\lim_{\varepsilon\downarrow 0}\,\frac{\mathcal{H}_{2-\varepsilon}^{\delta(\varepsilon)}-\mathcal{H}_2^{\delta(\varepsilon)}}{\varepsilon\log(1/\varepsilon)}$")
    ax2.set_title(r"(b) Non-commutativity of $\delta\downarrow 0$ and $\varepsilon\downarrow 0$ (Corollary 1.8)")
    ax2.grid(alpha=0.24, lw=0.6)
    ax2.legend(loc="lower right", frameon=True, framealpha=0.94, edgecolor="#cccccc", fontsize=8.1)

    fig.tight_layout(w_pad=2.2)
    here = os.path.dirname(os.path.abspath(__file__))
    repo_root = os.path.dirname(here)
    png_out = os.path.join(repo_root, "assets", "mesh-regimes.png")
    os.makedirs(os.path.dirname(png_out), exist_ok=True)
    fig.savefig(png_out, bbox_inches="tight", dpi=220)
    plt.close(fig)
    print("Saved:", png_out)


if __name__ == "__main__":
    main()
