"""Checks on grids.
python grids.py H 1       discrete constants with mesh 1/4, by the ratio of Dieker and Yakir (Example 1.1)
python grids.py kappa 1   kappa(theta) for theta = 2, ..., 6, and the heuristic formula for large theta
The last argument is the seed."""
import numpy as np, sys
from math import erf,log,pi,sqrt
from scipy.special import sici
rng=np.random.default_rng(int(sys.argv[2]))
g=0.5772156649015329
if sys.argv[1]=='H':
    d=.25; n=26; t=d*np.arange(-n,n+1)
    H2=2/d*(.5*(1+erf(d/2))-.5)
    for a in (1.95,1.998):
        A=np.abs(t); C=.5*(A[:,None]**a+A[None]**a-np.abs(t[:,None]-t[None])**a); k=np.arange(len(t))!=n
        L=np.zeros((len(t),len(t))); L[np.ix_(k,k)]=np.linalg.cholesky(C[np.ix_(k,k)]+1e-13*np.eye(2*n))
        q=[]
        for _ in range(20):
            X=sqrt(2)*rng.standard_normal((100000,len(t)))@L.T-A**a
            m=X.max(1); q.append(1/(d*np.exp(X-m[:,None]).sum(1)))
        q=np.concatenate(q); print(a,q.mean(),q.std()/sqrt(len(q)),'H2d',H2,'lift',q.mean()-H2)
else:
    w=.03
    def gw(y):
        y=np.abs(y); x=np.maximum(w*y,1e-300); s,c=sici(x); return np.where(y>0,y*y*((1-np.cos(x))/np.maximum(x*x,1e-300)+np.sin(x)/x-c),0)
    lw=log(1/w)+1.5-g
    for th in (2.,3.,4.,5.,6.):
        res=[]
        for u in (np.arange(40)+.5)/40:
            J=int(8/th)+3; y=th*(np.arange(-J,J+1)+u); G=gw(y); C=.5*(G[:,None]+G[None]-gw(y[:,None]-y[None]))
            L=np.linalg.cholesky(C+1e-11*np.eye(len(y))); Z=rng.standard_normal((25000,len(y)))
            for z in (Z,-Z): res.append((sqrt(2)*z@L.T-y*y).max(1))
        r=np.concatenate([(res[i]+res[i+1])/2 for i in range(0,80,2)])
        print(th,r.mean()-lw/2,r.std()/1000,'formula',-th*th/12-.5*log(th))
