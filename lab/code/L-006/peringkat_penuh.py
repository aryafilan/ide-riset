"""Apakah setiap peringkat penuh yang dicapai umpan diinduksi satu fungsi F (konveks atau konkaf)? Cari penyangkal."""
import numpy as np
from scipy.optimize import linprog
from umpan_bebas import topsis
rng=np.random.default_rng(3)
def lpr(X,ordr,t):
    lo=X.min(0);hi=X.max(0);G=(X-lo)**2 if t>0 else -(hi-X)**2
    D=np.array([np.r_[G[b]-G[a],X[b]-X[a]] for a,b in zip(ordr,ordr[1:])])
    return linprog(np.ones(D.shape[1]),A_ub=D,b_ub=-np.ones(len(D)),bounds=[(0,None)]*D.shape[1]).status==0
for m in (4,6,8):
  for n in (2,3,4):
    bad=tot=0; ex=None
    for it in range(60):
        X=rng.integers(0,13,(m,n)).astype(float)
        if (X.max(0)==X.min(0)).any(): continue
        w=np.ones(n); seen={}
        for _ in range(3000):
            z=np.exp(rng.uniform(-3,5,(2,n)))*(rng.random((2,n))<.7)
            l,u=X.min(0)-z[0],X.max(0)+z[1]; s,_,_=topsis(X,w,l,u); o=tuple(np.argsort(-s))
            g=np.min(-np.diff(s[list(o)]))
            if g>1e-6 and g>seen.get(o,(0,))[0]: seen[o]=(g,l,u,s)
        for o,v in seen.items():
            tot+=1
            if not(lpr(X,o,1) or lpr(X,o,-1)):
                bad+=1
                if ex is None or v[0]>ex[2][0]: ex=(X.tolist(),o,v)
    print(m,n,'peringkat tercapai',tot,'tidak diinduksi satu F',bad,ex)
