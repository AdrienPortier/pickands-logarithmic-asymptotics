"""direct simulation of sup(sqrt2 B - c|t|^alpha) with exact fBm covariance.
M = E sup for c=1 and P^{b,R} = E exp sup for b=3; prediction with the order-eps term."""
import numpy as np
from multiprocessing import Pool
g = 0.5772156649015329; K = 0.290
def run(a):
    eps, seed, nb = a; al = 2-eps; D = .01; x = np.arange(-450, 451)*D; ax = np.abs(x)**al
    C = .5*(ax[:, None]+ax[None, :]-np.abs(x[:, None]-x[None, :])**al)
    lam, Q = np.linalg.eigh(C); ok = lam > 1e-13*lam.max(); A = (Q[:, ok]*np.sqrt(lam[ok])).astype(np.float32); rng = np.random.default_rng([seed, int(1e4*eps)])
    i1 = 450+100; i2 = 450-100; vs = (2**al)/4; out = []
    for _ in range(nb):
        U = np.float32(2**.5)*(A @ rng.standard_normal((A.shape[1], 8000), dtype=np.float32)); r = []
        S = ((U[i1]-U[i2])/2).astype(float)**2/2; lamc = vs  # S/2 : slope N(0,2vs)
        c1 = S/2-vs/2; tilt = np.exp(S/8)-(1-vs/4)**-.5   # control for c=1 and c=4
        for s in (1, 2):
            m1 = (U[450 % s::s]-ax[450 % s::s, None].astype(np.float32)).max(0).astype(float)
            m4 = np.exp((U[450 % s::s]-4*ax[450 % s::s, None].astype(np.float32)).max(0).astype(float))
            r += [(m1-np.cov(m1, c1)[0, 1]/c1.var()*c1).mean(), (m4-np.cov(m4, tilt)[0, 1]/tilt.var()*tilt).mean()]
        out.append([2*r[0]-r[2], 2*r[1]-r[3]])
    return eps, np.array(out)
if __name__ == "__main__":
    E = (.1, .05, .02, .01)
    with Pool(8) as p: res = p.map(run, [(e, s, 40) for e in E for s in range(2)])
    for e in E:
        a = np.concatenate([r for q, r in res if q == e]); m = a.mean(0); s = a.std(0, ddof=1)/len(a)**.5; Lg = np.log(1/e)/4
        M0, M1 = .5+e*Lg, e*(K+.5-g/4-np.log(2)/2); b = 3; q = (1+b)/b; P0 = q**.5+e*Lg/(b*(1+b))**.5; P1 = e*(K+np.log(q/4)/4+.5-g/4)/(b*(1+b))**.5
        print(f"eps={e}: M sim {m[0]:.5f}+-{s[0]:.5f}  two terms {M0:.5f}  three {M0+M1:.5f} | P sim {m[1]:.5f}+-{s[1]:.5f}  two {P0:.5f}  three {P0+P1:.5f}")
