"""Penyangkal peringkat penuh (margin LP ternormalkan), contoh kecil alternatif tak terdominasi yang tak dapat menang."""
import numpy as np
from fractions import Fraction as Q
from scipy.optimize import linprog
from umpan_bebas import lp,nondom
X=np.array([[9,1],[0,9],[6,6],[4,10],[0,11],[3,4]],float); o=[2,0,3,4,1,5]
for t in (1,-1):
    lo=X.min(0);hi=X.max(0);G=(X-lo)**2 if t>0 else -(hi-X)**2
    D=np.array([np.r_[G[a]-G[b],X[a]-X[b]] for a,b in zip(o,o[1:])])
    r=linprog(np.r_[np.zeros(4),-1],A_ub=np.c_[-D,np.ones(5)],b_ub=np.zeros(5),A_eq=[[1]*4+[0]],b_eq=[1],bounds=[(0,None)]*4+[(None,None)])
    print('tanda',t,'margin terbesar',-r.fun)
l=[Q(-1,5),Q(-39,5)];u=[Q(52,5),Q(56,5)]
R=[[ (Q(int(x))-a)/(b-a) for x,a,b in zip(r,l,u)] for r in X]
v=[sum(x*x for x in r)/sum((1-x)**2 for x in r) for r in R]
print('urutan eksak',sorted(range(6),key=lambda i:-v[i]))
# contoh kecil 3 alternatif, 2 kriteria: p tak terdominasi, tidak dapat menang; dan p yang hanya menang lewat konkaf
best={}
for x in range(1,10):
    for y in range(1,10):
        Z=np.array([[x,y],[0,10],[10,0]],float)
        best.setdefault((lp(Z,{0},0) is not None, lp(Z,{0},-1) is not None),[]).append((x,y))
print({k:v for k,v in best.items()})
