"""Papier 08 : constante kappa de H_{2-e} = pi^{-1/2}(1 + (e/4) log(1/e) + kappa e + o(e)).
U gaussien, variogramme v(x) = 2 x^2 int_{w0|x|}^oo (1-cos u)/u^3 du = x^2 (log(1/w0) + 3/2 - gamma - log|x| + o(1)).
kappa = E sup_x (sqrt2 U(x) - x^2) - (log(1/w0) + 3/2 - gamma)/2, independant de w0 quand w0 -> 0.
"""
import numpy as np, sys
from scipy.special import sici
from multiprocessing import Pool
G = 0.5772156649015329
def I(a):  # int_a^oo (1-cos u)/u^3 du
    si, ci = sici(a)
    return (1-np.cos(a))/(2*a*a) + np.sin(a)/(2*a) - ci/2
def vario(x, w0):
    x = np.abs(x); out = np.zeros_like(x); k = x > 0
    out[k] = 2*x[k]**2*I(w0*x[k]); return out
def run(arg):
    w0, L, d, N, seed = arg
    x = np.arange(-int(L/d), int(L/d)+1)*d
    v = vario(x, w0)
    cov = 0.5*(v[:, None]+v[None, :]-vario(x[:, None]-x[None, :], w0))
    i0 = len(x)//2; keep = np.arange(len(x)) != i0
    C = cov[np.ix_(keep, keep)]
    w, Q = np.linalg.eigh(C); ok = w > 1e-13*w.max()
    A = Q[:, ok]*np.sqrt(w[ok]); y = -(x[keep]**2)
    ell = np.log(1/w0)+1.5-G
    # variable de controle : S^2/2 avec S = pente sur [-1,1], de moyenne connue
    j1 = np.argmin(abs(x[keep]-1)); j2 = np.argmin(abs(x[keep]+1))
    vs = vario(np.array([2.0]), w0)[0]/4
    rng = np.random.default_rng(seed); M = []; S = []
    for _ in range(N//20000):
        U = A @ rng.standard_normal((A.shape[1], 20000))
        M.append(np.maximum((np.sqrt(2)*U+y[:, None]).max(0), 0))
        S.append(((U[j1]-U[j2])/2)**2/2)
    M = np.concatenate(M); S = np.concatenate(S)-vs/2
    b = np.cov(M, S)[0, 1]/S.var(); Z = M-b*S
    return w0, d, Z.mean()-ell/2, Z.std()/np.sqrt(len(Z)), M.mean()
if __name__ == "__main__":
    jobs = [(w0, 12.0, d, 400000, s) for s, (w0, d) in enumerate([(0.1,.05),(0.03,.05),(0.01,.05),(0.003,.05),(0.01,.1),(0.01,.025)])]
    with Pool(3) as p:
        for w0, d, k, e, m in p.imap(run, jobs):
            print(f"w0={w0:6.3f} d={d:5.3f} kappa={k:.4f} +- {e:.4f}  C=kappa/sqrt(pi)={k/np.sqrt(np.pi):.4f}", flush=True)
