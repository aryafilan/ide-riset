"""L-003, Teorema 9: basis LP Teorema 6 (m=3) pada titik optimum diselesaikan simbolik dalam c (c_1=1).
Mencetak Phi_3 sebagai fungsi rasional. Jalankan dari folder ini."""
import sys;sys.path.insert(0,'.')
import tipe_pecahan_ringkas as T; T.METODE='highs-ds'
import numpy as np, sympy as sp
from scipy.sparse import vstack, csr_matrix
m=3;n=8;P=T.bangun(m);A,b,tot=P
c0=np.array([0.22282506312787537, 0.3775721629818556, 0.39960277389026894])
F,w,X,M,x=T.nilai(c0,P)
Ad=A.toarray()
c1,c2=sp.symbols('c1 c2',positive=True); cs=[sp.Integer(1),c1,c2]
# symbolic B rows
Brows=[]
for S in range(n):
    row=[0]*(tot+1)
    for j in range(m): row[j*n+S]=cs[j]
    row[tot]=-sum(cs[j] for j in range(m) if S>>j&1)
    Brows.append(row)
cn=c0/c0[0]
Bnum=np.array([[float(sp.sympify(e).subs({c1:cn[1],c2:cn[2]})) for e in r] for r in Brows])
s1=Ad@x-b; s2=Bnum@x
act1=[i for i in range(len(b)) if abs(s1[i])<1e-9]; act2=[i for i in range(n) if abs(s2[i])<1e-9]
nz=[k for k in range(tot+1) if abs(x[k])>1e-10]
print(len(act1),len(act2),len(nz),'F',F)
V=sp.symbols('v0:%d'%(tot+1))
eqs=[]
for i in act1: eqs.append(sum(int(Ad[i,k])*V[k] for k in nz if Ad[i,k]!=0)-int(b[i]))
for i in act2: eqs.append(sum(Brows[i][k]*V[k] for k in nz if Brows[i][k]!=0))
sol=sp.solve(eqs,[V[k] for k in nz],dict=True)
print(len(sol))
Fs=sp.factor(sp.simplify(sol[0][V[tot]])) if V[tot] in sol[0] else None
print(Fs)
print(float(Fs.subs({c1:cn[1],c2:cn[2]})))

