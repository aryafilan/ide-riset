"""Akibat 18: OWA dengan K skenario tetap. Reduksi Partition (bobot turun di suatu tempat) dan K! masalah linear (bobot tidak turun)."""
import random
from fractions import Fraction as Q
from itertools import product,permutations
random.seed(18); owa=lambda w,x:sum(a*b for a,b in zip(w,sorted(x,reverse=True)))
def bobot(K): 
    v=[random.randint(0,6) for _ in range(K)]; v[random.randrange(K)]+=1; return [Q(x,sum(v)) for x in v]
ya=tidak=0
for _ in range(1500):
    K=random.randint(2,5); w=bobot(K); i=next((i for i in range(K-1) if w[i]>w[i+1]),None)
    if i is None: continue
    n=random.randint(2,7); a=[random.randint(1,12) for _ in range(n)]; M=max(a)
    p=[K-j for j in range(K)]; p[i+1]=p[i]          # tidak naik, seri di i dan i+1
    if i+2<K: assert p[i+1]>p[i+2]
    if i: assert p[i-1]>p[i]
    v=[0]*K; v[i],v[i+1]=1,-1
    best=min(owa(w,[n*M*p[j]+t*v[j] for j in range(K)]) for t in {sum(s*b for s,b in zip(S,a)) for S in product((1,-1),repeat=n)})
    ada=any(sum(s*b for s,b in zip(S,a))==0 for S in product((1,-1),repeat=n))
    assert (best==n*M*owa(w,p))==ada; ya+=ada; tidak+=not ada
print("reduksi cocok:",ya,"ya,",tidak,"tidak")
c=0
for _ in range(400):                                # bobot tidak turun, lintasan bersisi rangkap
    K=random.randint(2,4); w=sorted(bobot(K)); n=random.randint(1,6)
    E=[[[random.randint(0,9) for _ in range(K)] for _ in(0,1)] for _ in range(n)]
    opt=min(owa(w,[sum(e[s][k] for e,s in zip(E,S)) for k in range(K)]) for S in product((0,1),repeat=n))
    kal=min(sum(min(sum(w[r]*x[k] for r,k in enumerate(P)) for x in e) for e in E) for P in permutations(range(K)))
    assert opt==kal; c+=1
print("K! masalah linear cocok:",c)
