"""L-003, sesi 2026-12-24 23.32 WIB: bukti eksak bagian lokal dari f_3 = alpha_3.
Kotak R: c=(1,c1,c2) dengan c1 dalam [C1L,C1H], c2 dalam [C2L,C2H] (lihat di bawah).
 (K) penyelesaian basis x(c) memenuhi semua syarat Teorema 6 pada R -> Phi_3 <= Phi_rumus pada R;
 (H) g = alpha_3*penyebut - pembilang konveks pada R; g dan gradiennya nol di titik kritis c* di R -> g >= 0.
Setiap ketaksamaan polinomial pada kotak dibuktikan dengan koefisien Bernstein rasional eksak (dengan
pembagian kotak bila perlu). Jalankan dari folder ini; perlu sympy, numpy, scipy."""
import sys,time
from math import comb
from fractions import Fraction as Fr
from itertools import product
import sympy as sp
exec(open('basis_simbolik_f3.py').read().split("Fs=sp.factor")[0])
Q=sp.Rational
KOTAK=((Fr(14,10),Fr(20,10)),(Fr(15,10),Fr(21,10)))
def bern_min(pol,kotak):
    """Koefisien Bernstein terkecil dari pol (dict eksponen->Fr) pada kotak."""
    nv=len(kotak);d=[max(e[i] for e in pol) for i in range(nv)]
    T={e:Fr(v) for e,v in pol.items()}
    for i,(lo,hi) in enumerate(kotak):      # x_i = lo + (hi-lo) u
        N={}
        for e,v in T.items():
            for k in range(e[i]+1):
                f=e[:i]+(k,)+e[i+1:]
                N[f]=N.get(f,0)+v*comb(e[i],k)*lo**(e[i]-k)*(hi-lo)**k
        T=N
        N={}
        for e,v in T.items():               # basis pangkat -> Bernstein pada variabel i
            for k in range(e[i],d[i]+1):
                f=e[:i]+(k,)+e[i+1:]
                N[f]=N.get(f,0)+v*Fr(comb(k,e[i]),comb(d[i],e[i]))
        T=N
    return min(T.values()) if len(T)==np.prod([x+1 for x in d]) else min(min(T.values()),0)
def positif(pol,kotak,tegas,dalam=0):
    m0=bern_min(pol,kotak)
    if m0>0 or (m0==0 and not tegas): return True
    if dalam>8: return False
    i=max(range(len(kotak)),key=lambda j:kotak[j][1]-kotak[j][0]);lo,hi=kotak[i];md=(lo+hi)/2
    return all(positif(pol,kotak[:i]+(q,)+kotak[i+1:],tegas,dalam+1) for q in ((lo,md),(md,hi)))
def kamus(e,var): return {k:Fr(int(v.p),int(v.q)) for k,v in sp.Poly(e,*var).terms()}
def taknegatif(e,nama):
    e=sp.cancel(sp.together(e))
    if e==0: return 'nol'
    p,q=sp.fraction(e);P,Qd=kamus(p,(c1,c2)),kamus(q,(c1,c2))
    if not positif(Qd,KOTAK,True):
        P={k:-v for k,v in P.items()};Qd={k:-v for k,v in Qd.items()}
        assert positif(Qd,KOTAK,True),('penyebut',nama)
    assert positif(P,KOTAK,False),('GAGAL',nama,sp.factor(p))
    return 'positif'
s=sol[0];xs=[sp.Integer(0)]*(tot+1)
for k in nz: xs[k]=sp.cancel(s.get(V[k],V[k]))
assert all(e.free_symbols<={c1,c2} for e in xs),'basis berderajat bebas'
if __name__=='__main__':
    rek={'nol':0,'positif':0}
    for k,e in enumerate(xs): rek[taknegatif(e,('x',k))]+=1
    for i in range(Ad.shape[0]):
        rek[taknegatif(int(b[i])-sum(int(Ad[i,k])*xs[k] for k in range(tot+1) if Ad[i,k]!=0),('A',i))]+=1
    for i in range(n):
        rek[taknegatif(-sum(Brows[i][k]*xs[k] for k in range(tot+1)),('ongkos',i))]+=1
    print('(K) TERBUKTI layak pada R; syarat identik nol / positif:',rek,flush=True)
    pem,pen=sp.fraction(sp.cancel(xs[tot]))
    if pen.subs({c1:Q(17,10),c2:Q(18,10)})<0: pem,pen=-pem,-pen
    print('Phi =',sp.factor(pem),'/',pen)
    # (H)
    f=sp.Symbol('f');kub=128185*f**3-254309*f**2+90732*f+16384
    aL,aH=Q(14236875637,10**10),Q(14236875639,10**10)
    assert kub.subs(f,aL)<0<kub.subs(f,aH)
    assert sp.Poly(kub,f).count_roots(aL,aH)==1 and sp.Poly(kub,f).count_roots(aH,None)==0
    g=sp.expand(f*pen-pem);KF=KOTAK+((Fr(int(aL.p),int(aL.q)),Fr(int(aH.p),int(aH.q))),)
    h11,h12,h22=sp.diff(g,c1,2),sp.diff(g,c1,c2),sp.diff(g,c2,2)
    ok1=positif(kamus(h11,(c1,c2,f)),KF,True);ok2=positif(kamus(sp.expand(h11*h22-h12**2),(c1,c2,f)),KF,True)
    print('(H) g_11>0:',ok1,' det Hesse>0:',ok2)
    # titik kritis eksak dalam Q(t)
    t=sp.Symbol('t');mt=sp.Poly(8*t**3+5*t**2-22*t-16,t);c2t=(40+9*t-8*t**2)/18
    def nolkah(e): 
        p,q=sp.fraction(sp.together(e));assert sp.rem(sp.Poly(sp.expand(q),t),mt).as_expr()!=0
        return sp.rem(sp.Poly(sp.expand(p),t),mt).is_zero
    ph=pem/pen;sb={c1:t,c2:c2t}
    assert mt.is_irreducible
    assert nolkah(sp.diff(ph,c1).subs(sb)) and nolkah(sp.diff(ph,c2).subs(sb))
    assert nolkah(kub.subs(f,ph.subs(sb)))
    r=[z for z in mt.intervals(eps=Q(1,10**14)) if z[0][0]>0];assert len(r)==1
    (lo,hi),_=r[0];val=[sp.N(e.subs(t,lo),15) for e in (t,c2t,ph.subs(sb))];print('titik kritis (1,c1,c2), nilai:',val)
    # c* di R: c2t turun pada t>9/16
    assert Q(14,10)<=lo and hi<=2 and Q(15,10)<=c2t.subs(t,hi) and c2t.subs(t,lo)<=Q(21,10)
    # nilai di c* berada pada (aL,aH): pembilang dan penyebut naik pada tiap peubah bila koefisien >=0
    assert all(v>=0 for p in (pem,pen) for v in sp.Poly(p,c1,c2).coeffs())
    a,bb,u,v=lo,hi,c2t.subs(t,hi),c2t.subs(t,lo)
    bw=pem.subs({c1:a,c2:u})/pen.subs({c1:bb,c2:v});at=pem.subs({c1:bb,c2:v})/pen.subs({c1:a,c2:u})
    assert aL<bw and at<aH
    print('titik kritis di R dan nilainya alpha_3 (eksak)')
    if ok1 and ok2: print('TERBUKTI: Phi_3(c) <= alpha_3 pada R, dengan kesamaan rumus di titik kritis')
