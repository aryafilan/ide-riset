"""Teorema 6: bobot OWA dengan K peringkat bukan nol. Tebak nilai peringkat istimewa
(anggota O u {0,1} atau salah satu dari dua blok bebas), tentukan nilai bebas dari kendala
yang ketat, lalu selesaikan masalah penugasan pakar ke posisi. Dibandingkan dengan enumerasi."""
import numpy as np, itertools, sys
from scipy.optimize import linear_sum_assignment
from mcc_eksak import exact
TOL=1e-9
def assign(o,c,n,R,v):
    lo=np.zeros(n); hi=np.zeros(n)
    for a in range(len(R)-1):
        for p in range(R[a]+1,R[a+1]): hi[p]=v[a]; lo[p]=v[a+1]
    for a,r in enumerate(R): lo[r]=hi[r]=v[a]
    C=c[:,None]*(np.maximum(lo[None]-o[:,None],0)+np.maximum(o[:,None]-hi[None],0))
    i,j=linear_sum_assignment(C); return C[i,j].sum()
def alg(o,c,w,eps):
    n=len(o); R=sorted({0,n-1}|{j for j in range(n) if w[j]>0}); q=len(R)
    lam1=np.array([-w[r] for r in R]); lam1[0]+=1      # y1-g<=eps
    lam2=np.array([w[r] for r in R]); lam2[-1]-=1      # g-yn<=eps
    O=sorted(set(o)|{0.,1.},reverse=True); best=np.inf; seen=set()
    def tryv(v):
        nonlocal best
        if np.any(np.diff(v)>TOL) or v[0]>1+TOL or v[-1]<-TOL: return
        if lam1@v>eps+1e-8 or lam2@v>eps+1e-8: return
        key=tuple(np.round(v,10))
        if key in seen: return
        seen.add(key); best=min(best,assign(o,c,n,R,v))
    # blok bebas = selang berurutan indeks R
    iv=[(a,b) for a in range(q) for b in range(a+1,q+1)]
    frees=[()]+[(x,) for x in iv]+[(x,y) for x in iv for y in iv if x[1]<=y[0]]
    for F in frees:
        fi=[i for a,b in F for i in range(a,b)]; rest=[i for i in range(q) if i not in fi]
        for vals in itertools.combinations_with_replacement(O,len(rest)):
            v=np.zeros(q); v[rest]=vals
            if not F: tryv(v); continue
            A=np.array([[l[a:b].sum() for a,b in F] for l in (lam1,lam2)]); B=eps-np.array([lam1@v,lam2@v])
            if len(F)==1:
                for h in (0,1):
                    if abs(A[h,0])>TOL:
                        u=v.copy(); u[F[0][0]:F[0][1]]=B[h]/A[h,0]; tryv(u)
            elif abs(np.linalg.det(A))>TOL:
                s=np.linalg.solve(A,B); u=v.copy()
                for (a,b),z in zip(F,s): u[a:b]=z
                tryv(u)
    return best
rng=np.random.default_rng(21); worst=0; N=0; med=0
for it in range(int(sys.argv[1])):
    n=int(rng.integers(3,7)); K=int(rng.integers(1,4)); w=np.zeros(n)
    if it%3==0 and n%2: w[n//2]=1; med+=1
    else: w[rng.choice(n,min(K,n),replace=False)]=rng.random(min(K,n))+.05; w/=w.sum()
    o=rng.random(n); c=rng.choice([1,10,100],n)*rng.random(n); eps=rng.uniform(.02,.2)
    e=exact(o,c,w,eps)[0]; g=alg(o,c,w,eps); N+=1
    if abs(e-g)>1e-6: print("BEDA",o,c,w,eps,e,g)
    worst=max(worst,abs(e-g))
print("instans",N,"median murni",med,"selisih terbesar",worst)
