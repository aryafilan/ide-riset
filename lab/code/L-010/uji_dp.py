"""(A) DP selang vs enumerasi penuh untuk gamma acak; (B) min_gamma V(gamma) = optimum OWA-MCC;
(C) pembulatan gamma dan satu potongan bebas ke kisi geometrik: rasio <= (1+d)^2."""
import numpy as np, itertools, sys, time
from mcc_eksak import exact
from dp_selang import *
rng=np.random.default_rng(int(sys.argv[2]) if len(sys.argv)>2 else 31); N=int(sys.argv[1]); t0=time.time()
def inst(nmax,it):
    n=int(rng.integers(3,nmax+1)); o=rng.random(n) if it%2 else rng.integers(0,11,n)/10
    c=rng.choice([1,3,10,100],n)*rng.uniform(.3,1,n); w=rng.dirichlet(np.ones(n)*rng.choice([.2,.5,2]))
    return n,o,c,w,float(rng.uniform(.03,.3))
bad=0; aktif=0
for it in range(N):
    n,o,c,w,eps=inst(6,it); op=clip(o,g:=rng.uniform(0,1),eps); lo=max(g-eps,0)
    d=dp_turun(op,c,w,lo,g); pts=sorted(set(op)|{lo}); best=np.inf
    for x in itertools.product(*[[p for p in pts if p<=v] for v in op]):
        x=np.array(x)
        if owa(x,w)<=g+1e-10: best=min(best,float(c@(op-x)))
    aktif+=best>1e-9 and best<np.inf
    bad+=not (abs(d-best)<1e-7 or d==best)
print("A: gamma acak",N,"yang perlu gerak",aktif,"ketidakcocokan",bad,"detik",round(time.time()-t0))
mx=0; arah={-1:0,0:0,1:0}; rmax=1; low=0; D=.1; lewat=0
for it in range(N):
    n,o,c,w,eps=inst(6,it); v,y,p=exact(o,c,w,eps)
    if v<1e-8: lewat+=1; continue
    g=float(np.array(w)@y); val,a=nilai(o,c,w,eps,g,tuple(y)); arah[a]+=1
    mx=max(mx,abs(val-v)); low=min(low,val-v)
    # C
    op=clip(o,g,eps); turun=owa(op,w)>=g
    O,G,Y=(o,g,y) if turun else (1-o,1-g,1-y[::-1]); ww=w if turun else w[::-1]
    br=[b for k in range(n) for b in (O[k]+eps,O[k]-eps)]+[0.]
    a0=max(b for b in br if b<=G+1e-9); nx=min([b for b in br if b>G+1e-9]+[1.])
    z=G-a0; G2=min(nx,a0+(1e-7*(1+D)**np.ceil(np.log(z/1e-7)/np.log(1+D)) if z>1e-7 else 0)) if z>1e-9 else G
    G2=max(G2,G)
    op2=clip(O,G2,eps); lo2=max(G2-eps,0); pts=sorted(set(op2)|{lo2},reverse=True); cuts=[]
    for u in pts[:-1]:
        nb=max(q for q in pts if q<u); cuts.append([u-s for s in 1e-4*(1+D)**np.arange(0,97) if u-s>nb+1e-9])
    b2=dp_turun(op2,c,ww,lo2,G2) if owa(op2,ww)>G2 else 0
    if owa(op2,ww)>G2+1e-12 and it%6==0:
        for cc in cuts:
            for q in cc: b2=min(b2,dp_turun(op2,c,ww,lo2,G2,(q,)))
        K=float(c@np.abs(O-op2)); rmax=max(rmax,(K+b2)/v)
print("B: instans",N-lewat,"selisih terbesar",mx,"selisih terendah",low,"arah turun/tanpa/naik",arah[-1],arah[0],arah[1])
print("C: rasio terbesar kisi d=0.1:",round(rmax,5),"batas",round((1+D)**2,3),"detik",round(time.time()-t0))
