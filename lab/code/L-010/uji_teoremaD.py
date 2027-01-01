"""Teorema 7: campuran rata-rata dan median. g=(1-lam)*rata-rata+lam*median.
Reduksi dari Subset Sum berkardinalitas q."""
import numpy as np, itertools, sys, time
from kelas import exact_cls
def inst(a,q,B,lam,e):
    m=len(a); D=sum(a)+1; v=8*D; d=[D+x for x in a]; Bp=q*D+B
    n=2*m+3+2*e; r=m+2+e; t=(1-lam)/n; sig=lam/t; M=max(sig+3,1/t+1)
    o=[v+2*D]*(q+1+e)+[v+x for x in d]+[v]*(m-q+1+e)+[0]
    c=[M]*(q+1+e)+[1+D/x for x in d]+[M]*(m-q+1+e)+[M]
    w=np.full(n,t); w[r-1]+=lam; assert len(o)==n and 2*r-1==n and sig>2*q+1,(sig,q)
    eps=t*(sum(o)-Bp)+lam*v
    return np.array(o),c,w,eps,q*D+Bp,v+2*D
rng=np.random.default_rng(9); tot={True:0,False:0}; bad=0; gap=9; t0=time.time()
for it in range(int(sys.argv[1])):
    m=int(rng.integers(2,4)); a=[]
    while len(a)<m:
        x=int(rng.integers(1,8)); 
        if x not in a: a.append(x)
    q=int(rng.integers(1,m)); sums=sorted({sum(s) for s in itertools.combinations(a,q)})
    B=int(rng.choice(sums)) if it%2 else int(rng.integers(1,sum(a)))
    lam=[0.75,0.5][it%2]; e=0
    while lam/((1-lam)/(2*m+3+2*e))<=2*q+1: e+=1
    o,c,w,eps,T,S=inst(a,q,B,lam,e)
    val,y,p,N=exact_cls(o/S,c,w,eps/S); val*=S
    yes=B in sums; ok=abs(val-T)<1e-5 if yes else val>T+1e-5
    if not yes: gap=min(gap,val-T)
    tot[yes]+=1; bad+=not ok
    if not ok: print("LANGGAR",a,q,B,lam,e,val,T)
print("instans ya/tidak",tot,"pelanggaran",bad,"celah terkecil kasus tidak",gap,"detik",round(time.time()-t0))
