"""L-003, telaah Teorema 9' (sesi 2026-12-25 02.32 WIB), jalur yang berbeda dari bukti_kotak_f3.py.
1. Penyelesaian basis x(c) diperiksa langsung pada syarat asli Teorema 6 (monoton terhadap taraf dan syarat
   pasangan S u T >= {t..m}), bukan pada LP ringkas. Kotak R dipetakan ke u,v>=0 lewat
   c1=(lo+hi*u)/(1+u); pecahan dengan semua koefisien pembilang dan penyebut sama tanda pasti taknegatif.
2. alpha_3 - rumus diperiksa eksak pada kisi rasional halus (uji, bukan bukti).
3. Batas bawah: nilai min Teorema 6 untuk bobot tipe w (pembulatan rasional) dihitung sebagai LP penuh."""
import sympy as sp,numpy as np,io,contextlib
from fractions import Fraction as Fr
with contextlib.redirect_stdout(io.StringIO()): exec(open('basis_simbolik_f3.py').read().split("Fs=sp.factor")[0])
s=sol[0];xs=[sp.Integer(0)]*(tot+1)
for k in nz: xs[k]=sp.cancel(s[V[k]])
u,v=sp.symbols('u v');Q=sp.Rational
def tanda(e,lv=0,kot=((Q(7,5),Q(2)),(Q(3,2),Q(21,10)))):
    """True bila e>=0 pada kotak: koefisien setanda, dengan pembagian kotak bila perlu."""
    p,q=e
    if p==0: return True
    def pos(p):
        P=sp.Poly(sp.numer(sp.together(p.subs({c1:(kot[0][0]+kot[0][1]*u)/(1+u),c2:(kot[1][0]+kot[1][1]*v)/(1+v)}))),u,v).coeffs()
        return 1 if min(P)>=0 else -1 if max(P)<=0 else 0
    a,b_=pos(p),pos(q)
    if a*b_==1: return True
    if a*b_==-1 or lv>6: return False
    i=lv%2;lo,hi=kot[i];md=(lo+hi)/2
    return all(tanda(e,lv+1,kot[:i]+(z,)+kot[i+1:]) for z in ((lo,md),(md,hi)))
X=[[xs[j*n+S] for S in range(n)] for j in range(m)];F=xs[tot];C=[sp.Integer(1),c1,c2];cek=0
def ok(e):
    global cek
    cek+=1;assert tanda(sp.fraction(sp.cancel(sp.together(e)))),e
for S in range(n):
    ok(X[0][S])
    for j in range(m-1): ok(X[j+1][S]-X[j][S])
    ok(F*sum(C[j] for j in range(m) if S>>j&1)-sum(C[j]*X[j][S] for j in range(m)))
    for T_ in range(S,n):
        for t in range(m):
            if all((S|T_)>>i&1 for i in range(t,m)): ok(X[t][S]+X[t][T_]-1)
print('syarat asli Teorema 6 terbukti pada R:',cek)
f=sp.lambdify((c1,c2),F,'math');al=Fr(14236875637822677,10**16)
print('maks rumus pada kisi 401x401:',max(float(f(Fr(7,5)+Fr(3*i,2000),Fr(3,2)+Fr(3*j,2000))) for i in range(401) for j in range(401)),'alpha_3',float(al))
from scipy.optimize import linprog
t=1.6944780111388217;cc=[1,t,(40+9*t-8*t*t)/18]
w={0:0.317233265435741,2:0.1305767461756086,3:0.059889225079572506,4:0.2687723963413147,5:0.04846086909442625}
A_=[];B_=[]
for S in range(n):
    for j in range(m-1): r=[0]*24;r[j*n+S]=1;r[(j+1)*n+S]=-1;A_.append(r);B_.append(0)
    for T_ in range(S,n):
        for q in range(m):
            if all((S|T_)>>i&1 for i in range(q,m)): r=[0]*24;r[q*n+S]-=1;r[q*n+T_]-=1;A_.append(r);B_.append(-1)
o=np.zeros(24)
for S,z in w.items():
    for j in range(m):o[j*n+S]=cc[j]*z
r=linprog(o,A_ub=A_,b_ub=B_,bounds=(0,None),method='highs')
print('min LP penuh / pembanding:',r.fun/sum(z*sum(cc[j] for j in range(m) if S>>j&1) for S,z in w.items()))
