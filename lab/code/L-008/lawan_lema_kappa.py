"""Mencari penyangkal lema kunci Teorema 16: kappa2 <= kappa1 untuk setiap g dan setiap dua titik yang diizinkan.
Peubahnya empat jangkar g dan dua titik (b,c) dengan d=1. Nilai positif berarti lema bertahan pada data itu."""
import numpy as np
from scipy.optimize import differential_evolution
R0=5-2*2**.5
def sela(v,r):
    # g ditentukan oleh jangkar (0,f),(u,G),(w,E),(1,1/2); nilai g di c: batas bawah dari semua jangkar
    f=.5*10**(-6*v[0]); u=10**(-6*v[1]); w=10**(-6*v[2])
    G=max(f,u/2)+v[3]*(min(.5,u+f*(1-u))-max(f,u/2)); E=max(f,w/2)+v[4]*(min(.5,w+f*(1-w))-max(f,w/2))
    A=[(0.,f),(u,G),(w,E),(1.,.5)]
    pelanggaran=0
    for (p,P) in A:
        for (q,Q) in A:
            if p<q:
                pelanggaran+=max(0,P-Q)+max(0,Q-P*q/p if p>0 else 0)+max(0,Q-((1-q)/(1-p)*P+(q-p)/(1-p)))
    if pelanggaran>1e-12: return 5+pelanggaran
    g=lambda c:max([f]+[min(1,c/p)*P for p,P in A if p>0])
    def F(b,c): return max(g(c),min(1,b+c)/2,(1-f)*b)
    c2=10**(-6*v[5]);b2=c2*v[6];c1=10**(-6*v[7]);b1=c1*v[8]
    if v[9]<.3:b2=0
    if v[10]<.3:b1=0
    # titik 2: kemiringan negatif; titik 1: positif (rumus persis dengan faktor 1-b)
    k2=-9.;k1=9.
    for b,c in((b2,c2),(b1,c1)):
        for p,P in A:
            D=(c-b)-p*(1-b); N=r*F(b,c)-b-(1-b)*P
            if D<-1e-12:k2=max(k2,N/D)
            elif D>1e-12:k1=min(k1,N/D)
    return min(k1,3)-max(k2,-3)
for r,nm in((R0,"r = 5-2sqrt2"),(R0-.01,"r - 0.01 (kontrol)"),(R0-.1,"r - 0.1 (kontrol)")):
    h=[]
    for seed in range(4):
        q=differential_evolution(sela,[(0,1)]*11,args=(r,),seed=seed,maxiter=700,popsize=14,tol=1e-12,polish=False); h.append(q.fun)
    print(nm,"kappa1-kappa2 terkecil",min(h),flush=True)
# kisi acak besar
rng=np.random.default_rng(3); m=min(sela(rng.random(11)**rng.choice([.3,1,3]),R0) for _ in range(100000)); print("acak 100000: terkecil",m)
