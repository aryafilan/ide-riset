"""Pembulatan biaya ke bawah kelipatan u = d*V/m pada DP selang (Teorema 12), gamma tetap; dan waktu DP."""
import numpy as np, time
from dp_selang import *
rng=np.random.default_rng(5); worst=0; N=0; bad=0; d=.1
for it in range(300):
    n=int(rng.integers(4,8)); o=rng.random(n); c=rng.choice([1,3,10,100],n)*rng.uniform(.3,1,n); w=rng.dirichlet(np.ones(n)*.5)
    eps=rng.uniform(.05,.3); g=rng.uniform(0,1); op=clip(o,g,eps); lo=max(g-eps,0)
    V=dp_turun(op,c,w,lo,g)
    if not 1e-9<V<np.inf: continue
    m=len(set(op)); u=d*V/m; r=dp_turun(op,c,w,lo,g,(),lambda z:u*np.floor(z/u+1e-9)); N+=1
    bad+=not (r<=V+1e-9 and V<=r+m*u+1e-9); worst=max(worst,(V-r)/V)
print("pembulatan: instans",N,"pelanggaran",bad,"kekurangan relatif terbesar",round(worst,4),"batas",d)
for n in (6,8,10,12,14):
    o=rng.random(n); c=rng.integers(1,10,n).astype(float)+rng.random(n)*1e-3; w=rng.dirichlet(np.ones(n)); eps=.3; g=.45
    op=clip(o,g,eps); t=time.time(); u=.01
    V=dp_turun(op,c,w,g-eps,g-.05,(),lambda z:u*np.floor(z/u+1e-9)); print("n",n,"nilai",V,"detik",round(time.time()-t,2),flush=True)
