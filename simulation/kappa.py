"""Monte Carlo value of kappa and of the grid function kappa(theta).
G_w: centred Gaussian, G_w(0)=0, variogram g_w(y)=2 int_w^oo (1-cos(u y)) u^-3 du = 2 y^2 I(w|y|).
kappa(theta)=lim_{w->0} E sup_{y in theta(Z+U)}(sqrt2 G_w(y)-y^2) - (log(1/w)+3/2-gamma)/2.
Control variate: half the square of the mean slope on [-1,1]. Nested grids; the loss is linear in the mesh."""
import numpy as np, sys
from multiprocessing import Pool
from kappa_pickands import vario, G
D, L = 0.01, 5.0
def run(a):
    w, seed, nb = a
    x = np.arange(-int(round(L/D)), int(round(L/D))+1)*D; n = len(x); i0 = n//2; k = int(round(1/D))
    v = vario(x, w); C = .5*(v[:, None]+v[None, :]-vario(x[:, None]-x[None, :], w))
    lam, Q = np.linalg.eigh(C); ok = lam > 1e-14*lam.max(); A = (Q[:, ok]*np.sqrt(lam[ok])).astype(np.float32)
    vs = vario(np.array([2.0]), w)[0]/4; ell = np.log(1/w)+1.5-G; rng = np.random.default_rng([seed, int(1/w)])
    steps = (1, 2, 4); th = (10, 20, 30, 40, 60, 80, 100, 150, 200, 300); acc = []
    y2 = (x**2).astype(np.float32)[:, None]
    for _ in range(nb):
        U = A @ rng.standard_normal((A.shape[1], 8000), dtype=np.float32); W = np.float32(2**.5)*U-y2
        S = ((U[i0+k]-U[i0-k])/2)**2/2-vs/2; row = []
        for s in steps: row.append(W[i0 % s::s].max(0))
        for s in th: p = rng.integers(0, s); row.append(W[p::s].max(0))
        row = np.array(row, dtype=float); S = S.astype(float)
        b = ((row-row.mean(1, keepdims=True))*(S-S.mean())).mean(1)/S.var()
        acc.append((row-b[:, None]*S).mean(1)-ell/2)
    return w, np.array(acc)
if __name__ == "__main__":
    with Pool(8) as p: res = p.map(run, [(w, s, 40) for w in (0.1, 0.03) for s in range(4)])
    for w in (0.1, 0.03):
        a = np.concatenate([r for q, r in res if q == w]); m = a.mean(0); e = a.std(0, ddof=1)/len(a)**.5
        ex = 2*a[:, 0]-a[:, 1]; print(f"w={w}: mesh .01/.02/.04 {m[:3].round(4)} extrapolated {ex.mean():.4f} +- {ex.std(ddof=1)/len(a)**.5:.4f}")
        print("  kappa(theta):", {t*D: (round(x, 4), round(y, 4)) for t, x, y in zip((10, 20, 30, 40, 60, 80, 100, 150, 200, 300), m[3:], e[3:])})
