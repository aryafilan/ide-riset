"""L-003, sesi 2026-12-24 23.32 WIB: f_3 >= alpha_3 secara eksak.
Dual LP Teorema 6 pada titik kritis c*=(1,t,(40+9t-8t^2)/18), 8t^3+5t^2-22t-16=0, diselesaikan dalam Q(t).
Tanda diperiksa dengan selang rasional untuk t. Jalankan dari folder ini."""
from bukti_kotak_f3 import *
from scipy.optimize import linprog
t=sp.Symbol('t');mt=sp.Poly(8*t**3+5*t**2-22*t-16,t);c2t=(40+9*t-8*t**2)/18
lo,hi=[z for z in mt.intervals(eps=Q(1,10**30)) if z[0][0]>0][0][0]
def red(e):  # wakil polinom berderajat <3 dalam Q(t)
    p,q=sp.fraction(sp.together(e));p=sp.Poly(p,t);q=sp.Poly(q,t)
    return (p*sp.invert(q,mt)).rem(mt) if q.degree()>0 else p.rem(mt)*sp.Poly(1/q.as_expr(),t)
def tanda(p):
    """Tanda eksak elemen Q(t): 0 atau tanda lewat aritmetika selang."""
    if p.is_zero: return 0
    a=b_=Q(0)
    for (k,),v in p.terms():
        l,h=v*lo**k,v*hi**k          # t>0
        a+=min(l,h);b_+=max(l,h)
    assert a*b_>0,'selang belum cukup kecil';return 1 if a>0 else -1
tv=float(lo);cc=[1,tv,float(c2t.subs(t,lo))]
F,w,X,M,x=T.nilai(cc,P)
Bn=np.array([[float(sp.sympify(e).subs({c1:cc[1],c2:cc[2]})) for e in r] for r in Brows])
AA=np.vstack([Ad,Bn]);bb=np.concatenate([b,np.zeros(n)]);o=np.zeros(tot+1);o[-1]=1
r=linprog(o,A_ub=AA,b_ub=bb,bounds=(0,None),method='highs-ds');lam=-r.ineqlin.marginals
sup=[i for i in range(len(bb)) if lam[i]>1e-9];print('nilai',r.fun,'dukungan dual',len(sup))
baris=lambda i:[sp.Integer(int(v)) for v in Ad[i]] if i<len(b) else [sp.sympify(e).subs({c1:t,c2:c2t}) for e in Brows[i-len(b)]]
R={i:baris(i) for i in sup}
rc=[o[k]+lam@AA[:,k] for k in range(tot+1)];ketat=[k for k in range(tot+1) if abs(rc[k])<1e-9]
# sistem linear atas Q(t): sum lam_i A_ik = -o_k untuk k ketat; eliminasi Gauss dengan elemen Q[t]/mt
Mx=[[red(R[i][k]) for i in sup]+[red(sp.Integer(-1 if k==tot else 0))] for k in ketat]
piv=[];row=0;ns=len(sup)
for col in range(ns):
    p=next((i for i in range(row,len(Mx)) if not Mx[i][col].is_zero),None)
    assert p is not None,'dual tak tunggal'
    Mx[row],Mx[p]=Mx[p],Mx[row];inv=sp.invert(Mx[row][col],mt)
    Mx[row]=[(e*inv).rem(mt) for e in Mx[row]]
    for i in range(len(Mx)):
        if i!=row and not Mx[i][col].is_zero:
            q=Mx[i][col];Mx[i]=[(u-q*v).rem(mt) for u,v in zip(Mx[i],Mx[row])]
    row+=1
assert all(r_[-1].is_zero for r_ in Mx[row:]),'sistem tak konsisten'
L=[Mx[i][-1] for i in range(ns)]
assert all(tanda(l)>=0 for l in L)
for k in range(tot+1):
    e=red(sp.Integer(int(o[k])))
    for l,i in zip(L,sup): e=(e+l*red(R[i][k])).rem(mt)
    assert tanda(e)>=0,k
nil=sp.Poly(0,t)
for l,i in zip(L,sup):
    if i<len(b): nil=(nil-l*int(b[i])).rem(mt)
z=(128185*nil**3-254309*nil**2+90732*nil+sp.Poly(16384,t)).rem(mt)
assert z.is_zero
print('nilai dual dalam Q(t):',nil.as_expr(),'=',sp.N(nil.as_expr().subs(t,lo),20))
print('bobot tipe w_S (S sebagai bit):')
for l,i in zip(L,sup):
    if i>=len(b): print(' ',[j+1 for j in range(m) if (i-len(b))>>j&1],l.as_expr(),float(l.as_expr().subs(t,lo)))
print('TERBUKTI: f_3 >= Phi_3(c*) >= alpha_3')
