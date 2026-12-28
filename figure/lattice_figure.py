"""Figure 2 of the paper: the lattice formula near alpha = 2 and the function kappa(theta)."""
import csv
from pathlib import Path
import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from scipy.stats import norm
plt.rcParams.update({'font.family': 'serif', 'mathtext.fontset': 'cm', 'font.size': 9})
HERE = Path(__file__).resolve().parent
rows = [[float(c) for c in r] for r in list(csv.reader((HERE.parent / 'simulation/lattice_constants.csv').open()))[1:]]
J = lambda a, d: (2 * norm.cdf(d ** (a / 2) / 2 ** .5) - 1) / d
fig, (ax, bx) = plt.subplots(1, 2, figsize=(7.2, 3.1))
for a, c, m, ls in ((1.9, '#1f5fa8', 'o', '-'), (1.95, '#b5472f', 's', '--'), (1.99, 'k', '^', '-.')):
    e = 2 - a
    d = np.geomspace(e ** .5, 1.6, 200); ax.plot(d, J(a, d), color=c, ls=ls, lw=1.5)
    d = np.geomspace(.035, e ** .5, 200); ax.plot(d, J(a, d), color=c, ls=':', lw=.9)
    ax.plot([e ** .5], [J(a, e ** .5)], '|', color=c, ms=13, mew=1.4)
    r = [x for x in rows if x[0] == a]
    ax.plot([x[1] for x in r], [x[2] for x in r], m, color=c, ms=4.2, mfc='w', label=rf'$\alpha={a}$')
ax.set_xscale('log'); ax.set_xticks([.05, .1, .2, .5, 1], ['0.05', '0.1', '0.2', '0.5', '1']); ax.minorticks_off()
ax.set_ylim(.46, .66); ax.set_xlabel(r'$\delta$'); ax.set_ylabel(r'$\mathcal{H}_\alpha^\delta$'); ax.set_title('(a)', fontsize=9)
ax.legend(frameon=False, fontsize=8, loc='lower left')
t = np.array([0, .1, .2, .3, .4, .6, .8, 1, 1.5, 2, 3, 4, 5, 6])
k = np.array([.292, .247, .203, .158, .113, .021, -.072, -.168, -.418, -.689, -1.298, -2.026, -2.885, -3.898])
s = np.linspace(.2, 6.2, 400)
bx.plot(s, -s ** 2 / 12 - np.log(s) / 2, color='#1f5fa8', lw=1.5, label=r'$-\theta^2/12-\frac{1}{2}\log\theta$')
bx.plot(t, k, 'ko', ms=4, label='simulated values')
bx.set_ylim(-4.2, 1); bx.set_xlabel(r'$\theta$'); bx.set_ylabel(r'$\kappa(\theta)$'); bx.set_title('(b)', fontsize=9)
bx.legend(frameon=False, fontsize=8, loc='lower left')
for q in (ax, bx): q.grid(color='0.92'); q.spines[['top', 'right']].set_visible(False)
fig.tight_layout()
fig.savefig(HERE.parent / 'paper/figures/lattice-constants.pdf')
fig.savefig(HERE.parent / 'assets/lattice-constants.png', dpi=200)
