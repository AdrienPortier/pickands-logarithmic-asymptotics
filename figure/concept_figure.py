"""Figure of the README on the vertical tangent at alpha = 2 and on the accuracy of the expansion.

Reads the published estimates of Dieker and Yakir (2014) from dieker_yakir.csv; no simulation is run.
Usage: python concept_figure.py [output folder]   (default: ../assets)
"""
import csv, os, sys
import numpy as np
from scipy.special import gamma, digamma
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

plt.rcParams.update({'font.family': 'serif', 'font.size': 13, 'text.usetex': True,
                     'text.latex.preamble': r'\usepackage[T1]{fontenc}\usepackage{lmodern,amsmath}'})
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, '..', 'assets')
INK, GREY, BLUE, ORANGE = '#1f2328', '#6e7781', '#1f6feb', '#bc4c00'
H2, K, KAPPA = 1 / np.sqrt(np.pi), 1 / (4 * np.sqrt(np.pi)), 0.291   # KAPPA is simulated (folder simulation)

rows = [r for r in csv.DictReader(open(os.path.join(HERE, 'dieker_yakir.csv'))) if float(r['alpha']) >= 1.84]
a = np.array([float(r['alpha']) for r in rows]); est = np.array([float(r['estimate']) for r in rows])
lo = np.array([float(r['lower']) for r in rows]); hi = np.array([float(r['upper']) for r in rows])

fig, (ax, bx) = plt.subplots(2, 1, figsize=(10.6, 9.2))
al = np.linspace(1.84, 2, 2000)[:-1]; eps = 2 - al
two = H2 + K * eps * np.log(1 / eps)
ax.plot(al, two, color=BLUE, lw=2.2, label=r'two terms: $\frac{1}{\sqrt\pi}+\frac{1}{4\sqrt\pi}(2-\alpha)\log\frac{1}{2-\alpha}$ (proved)')
ax.plot(al, two + KAPPA * H2 * eps, color=GREY, lw=1.6, ls=(0, (1, 1.6)), label=r'same $+\,\frac{\kappa}{\sqrt\pi}(2-\alpha)$ (proved), with the simulated value $\kappa=0.291$')
ax.plot(al, 1 / gamma(1 / al), color=ORANGE, lw=1.5, ls='--', label=r'$1/\Gamma(1/\alpha)$, former conjecture, finite slope')
ax.errorbar(a, est, yerr=[est - lo, hi - est], fmt='o', color=INK, ms=5, capsize=3, lw=1.1,
            label='Dieker--Yakir (2014): estimate and bounds')
ax.plot(2, H2, 'D', color=INK, ms=6); ax.annotate(r'$\mathcal H_2=1/\sqrt\pi$', (2, H2), (1.95, 0.551), fontsize=13,
                                                  arrowprops=dict(arrowstyle='-', color=INK, lw=0.8))
ax.set_xlim(1.84, 2.006); ax.set_ylim(0.545, 0.66)
ax.set_xlabel(r'$\alpha$'); ax.set_ylabel(r'$\mathcal H_\alpha$')
ax.spines[['top', 'right']].set_visible(False)
ax.legend(loc='upper right', frameon=False, fontsize=12)
ax.set_title(r'(a) Near $\alpha=2$: the proved expansion and the published estimates', loc='left', fontsize=14)

e = np.logspace(-12, -1, 400)
bx.plot(e, K * (np.log(1 / e) - 1), color=BLUE, lw=2.2, label=r'slope of the two-term formula, $\frac{\log(1/(2-\alpha))-1}{4\sqrt\pi}$')
s0 = -digamma(0.5) / gamma(0.5) / 4
bx.axhline(s0, color=ORANGE, lw=1.5, ls='--', label=r'slope of $1/\Gamma(1/\alpha)$ at $\alpha=2$: $%.3f$' % s0)
e1 = np.exp(-(1 / K + 1))
bx.plot([e1], [1], 'o', color=INK, ms=5)
bx.annotate(r'slope $1$ at $2-\alpha\approx3\times10^{-4}$', (e1, 1), (2e-6, 0.55), fontsize=12.5,
            arrowprops=dict(arrowstyle='-', color=INK, lw=0.8))
bx.set_xscale('log'); bx.invert_xaxis(); bx.set_ylim(0, 4.2)
bx.set_xlabel(r'distance $2-\alpha$ to the endpoint (logarithmic scale)'); bx.set_ylabel(r'steepness $-\,d\mathcal H_\alpha/d\alpha$')
bx.spines[['top', 'right']].set_visible(False)
bx.legend(loc='upper left', frameon=False, fontsize=12)
bx.set_title(r'(b) Vertical tangent: the slope grows without bound, like a logarithm', loc='left', fontsize=14)
fig.tight_layout()
fig.savefig(os.path.join(OUT, 'vertical-tangent.png'), dpi=150, facecolor='white')
print('wrote', os.path.join(OUT, 'vertical-tangent.png'))
