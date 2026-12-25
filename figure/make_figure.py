"""Figure 1 of the paper: simulated Pickands constants near alpha = 2 and the expansion."""
import csv
from pathlib import Path
import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from scipy.special import gamma
plt.rcParams.update({'font.family':'serif','mathtext.fontset':'cm','font.size':9})
HERE=Path(__file__).resolve().parent
with (HERE/'dieker_yakir.csv').open(encoding='utf-8',newline='') as file: rows=[r for r in csv.DictReader(file) if float(r['alpha'])>=1.8]
a,H,lo,hi=(np.array([float(r[k]) for r in rows]) for k in ('alpha','estimate','lower','upper'))
k=.291; r=np.pi**-.5
fig,ax=plt.subplots(1,2,figsize=(7.2,3.05))
e=np.linspace(1e-6,.21,800); x=2-e
kw=[dict(color='#1f5fa8',ls='-',lw=1.6),dict(color='#1f5fa8',ls=':',lw=1.6),dict(color='0.45',ls='--',lw=1.3)]
lab=['expansion with $\\kappa$','logarithmic part','$1/\\Gamma(1/\\alpha)$']
c=[r*(1+e/4*np.log(1/e)+k*e),r*(1+e/4*np.log(1/e)),1/gamma(1/x)]
for y,s,l in zip(c,kw,lab): ax[0].plot(x,y,label=l,**s)
ax[0].errorbar(a,H,yerr=[H-lo,hi-H],fmt='o',ms=4,color='k',capsize=2,lw=.8,label='simulation')
ax[0].plot([2],[r],'D',ms=4.5,mfc='w',mec='k',label='exact value'); ax[0].set_xlabel(r'$\alpha$'); ax[0].set_ylabel(r'$\mathcal{H}_\alpha$'); ax[0].set_title('(a)',fontsize=9); ax[0].legend(frameon=False,fontsize=7.8)
L=np.linspace(1.4,9,300); e=np.exp(-L)
c=[L/4+k,L/4,(1/gamma(1/(2-e))/r-1)/e]
for y,s in zip(c,kw): ax[1].plot(L,y,**s)
e=2-a; n=lambda h:(h/r-1)/e
ax[1].errorbar(np.log(1/e),n(H),yerr=[n(H)-n(lo),n(hi)-n(H)],fmt='o',ms=4,color='k',capsize=2,lw=.8)
ax[1].set_xlabel(r'$\log(1/\varepsilon)$'); ax[1].set_ylabel(r'$(\sqrt{\pi}\,\mathcal{H}_\alpha-1)/\varepsilon$'); ax[1].set_title('(b)',fontsize=9); ax[1].set_ylim(0,2.7)
for q in ax: q.grid(color='0.92'); q.spines[['top','right']].set_visible(False)
fig.tight_layout(); fig.savefig(HERE.parent/'paper'/'figures'/'known-values-near-2.pdf'); fig.savefig(HERE.parent/'assets'/'known-values-near-2.png',dpi=200)
