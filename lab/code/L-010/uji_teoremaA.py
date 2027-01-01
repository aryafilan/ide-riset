"""Teorema 5: reduksi Subset Sum -> OWA-MCC dengan dua nilai biaya 1 dan M, bobot 0 atau 1/m.
Ambang biaya theta*B; tercapai tepat bila ada himpunan bagian berjumlah B."""
import numpy as np, itertools, sys, time
from kelas import exact_cls
def inst(a,B,M,theta):
    m=len(a); L=theta*sum(a); K0=2*m; o=[];c=[];w=[]
    q=2*L
    for ai in a:
        p=q-theta*ai; o+=[q,p+ai,p]; c+=[1,M,M]; w+=[0,1/m,0]; q=p
    o+=[0]*K0; c+=[M]*K0; w+=[0]*K0
    G0=m*(np.array(w)@np.array(o)); eps=(G0-B)/m
    return np.array(o)/(2*L),c,w,eps/(2*L),2*L
rng=np.random.default_rng(5); t0=time.time(); tot={True:0,False:0}; bad=0; gap=9
for it in range(int(sys.argv[1])):
    m=int(rng.integers(2,4)) if it%8 else 4
    a=[int(v) for v in rng.integers(1,12,m)]; B=int(rng.integers(1,sum(a)))
    M,theta=[(2,1.5),(1.2,1.1),(10,1.5)][it%3]
    o,c,w,eps,S=inst(a,B,M,theta)
    v,y,p,N=exact_cls(o,c,w,eps); v*=S
    yes=any(sum(s)==B for r in range(m+1) for s in itertools.combinations(a,r))
    ok=(abs(v-theta*B)<1e-6) if yes else (v>theta*B+1e-6)
    if not yes: gap=min(gap,v-theta*B)
    tot[yes]+=1; bad+=not ok
    if not ok: print("LANGGAR",a,B,M,theta,v,theta*B)
print("instans ya/tidak",tot,"pelanggaran",bad,"celah terkecil kasus tidak",round(gap,4),"detik",round(time.time()-t0))
