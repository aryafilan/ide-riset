"""L-003, sesi 2026-12-24 23.32 WIB: percobaan m=4. Cari c optimum (L-BFGS-B dari beberapa awal),
lalu selesaikan basis LP Teorema 6 secara simbolik dalam c=(1,c1,c2,c3) bila basisnya tunggal."""
import sys;sys.path.insert(0,'.')
import tipe_pecahan_ringkas as T; T.METODE='highs-ds'
import numpy as np, sympy as sp
from scipy.optimize import minimize
m=4;n=16;P=T.bangun(m);A,b,tot=P;Ad=A.toarray()
best=(0,None)
def fg(z):
    global best
    c=np.exp(z);F,w,X,M,_=T.nilai(c,P)
    if F>best[0]: best=(F,c/c[0])
    return -F,-((X-F*M)@w)*c
rng=np.random.default_rng(3)
for r in range(12):
    minimize(fg,np.log(rng.uniform(0.5,2,m)),jac=True,method='L-BFGS-B',options=dict(maxiter=200,ftol=1e-15,gtol=1e-12))
F0,cn=best;print('F',repr(F0),'c',cn.tolist())
F,w,X,M,x=T.nilai(cn,P)
print('dukungan tipe',[ [j+1 for j in range(m) if S>>j&1] for S in range(n) if w[S]>1e-9])
cs=[sp.Integer(1)]+list(sp.symbols('c1:4',positive=True));C=cs[1:]
Brows=[]
for S in range(n):
    row=[0]*(tot+1)
    for j in range(m): row[j*n+S]=cs[j]
    row[tot]=-sum(cs[j] for j in range(m) if S>>j&1);Brows.append(row)
sub=dict(zip(C,cn[1:]))
s1=Ad@x-b;Bn=np.array([[float(sp.sympify(e).subs(sub)) for e in r] for r in Brows]);s2=Bn@x
act1=[i for i in range(len(b)) if abs(s1[i])<1e-9];act2=[i for i in range(n) if abs(s2[i])<1e-9]
nz=[k for k in range(tot+1) if abs(x[k])>1e-10];print('aktif',len(act1)+len(act2),'tak nol',len(nz))
V=sp.symbols('v0:%d'%(tot+1))
eqs=[sum(int(Ad[i,k])*V[k] for k in nz if Ad[i,k]) - int(b[i]) for i in act1]+[sum(Brows[i][k]*V[k] for k in nz if Brows[i][k]!=0) for i in act2]
Mx,rhs=sp.linear_eq_to_matrix(eqs,[V[k] for k in nz]);print('rank',Mx.rank(),'peubah',len(nz))
sol=sp.solve(eqs,[V[k] for k in nz],dict=True)
Fs=sp.factor(sp.cancel(sol[0][V[tot]]));print('Phi_4 =',Fs);print('cek',float(Fs.subs(sub)),F)
open('rumus_phi4.txt','w').write(str(Fs)+'\n')
