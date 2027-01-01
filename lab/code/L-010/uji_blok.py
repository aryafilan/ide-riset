"""Proposisi 3: ada penyelesaian optimal dengan paling banyak dua blok nilai di luar O={o_k} U {0,1}.
Diperiksa pada penyelesaian simpul (HiGHS mengembalikan titik ekstrem untuk permutasi optimal)."""
import numpy as np
from mcc_eksak import exact
rng=np.random.default_rng(11); mx=0; N=0
for it in range(200):
    n=int(rng.integers(3,7)); o=rng.random(n); c=rng.choice([1,10,100],n)*rng.random(n)
    w=rng.dirichlet(np.ones(n)*0.5); eps=rng.uniform(.02,.2)
    v,y,p=exact(o,c,w,eps); N+=1
    vals=np.unique(np.round(y,9)); O=np.r_[o,0,1]
    free=[u for u in vals if np.min(np.abs(O-u))>1e-7]
    mx=max(mx,len(free))
print("instans",N,"banyak blok bebas terbesar",mx)
