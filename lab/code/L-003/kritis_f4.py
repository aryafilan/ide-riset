"""L-003, sesi 2026-12-24 23.32 WIB: titik kritis rumus Phi_4 (basis_f4.py) pada 60 angka, lalu
pengenalan polinomial minimal nilainya dengan PSLQ (mpmath.findpoly). Hasil pengenalan hanya teruji."""
import sympy as sp, mpmath as mp
mp.mp.dps=80
c1,c2,c3=sp.symbols('c1:4',positive=True)
Fs=sp.sympify(open('rumus_phi4.txt').read(),locals={'c1':c1,'c2':c2,'c3':c3})
g=[sp.lambdify((c1,c2,c3),sp.diff(Fs,v),'mpmath') for v in (c1,c2,c3)]
x=mp.findroot(lambda a,b,c:[gi(a,b,c) for gi in g],(mp.mpf('0.8080511325503136'),mp.mpf('0.7685083454259537'),mp.mpf('0.817081755114375')))
val=sp.lambdify((c1,c2,c3),Fs,'mpmath')(*x)
print('c*',[mp.nstr(v,30) for v in x]);print('f4',mp.nstr(val,60))
for d in range(2,13):
    p=mp.findpoly(val,d,maxcoeff=10**12)
    if p: print('derajat',d,p);break
else: print('tak dikenali sampai derajat 12, koefisien 1e12')
for v,nm in zip(x,('c1','c2','c3')):
    for d in range(2,13):
        p=mp.findpoly(v,d,maxcoeff=10**10)
        if p: print(nm,'derajat',d,p);break
H=sp.hessian(Fs,(c1,c2,c3));Hn=sp.lambdify((c1,c2,c3),H,'mpmath')(*x)
print('nilai eigen Hesse',[mp.nstr(e,6) for e in mp.eig(mp.matrix(Hn))[0]])
if __name__=='__main__':
    mp.mp.dps=400
    x=mp.findroot(lambda a,b,c:[gi(a,b,c) for gi in g],tuple(x));val=sp.lambdify((c1,c2,c3),Fs,'mpmath')(*x)
    for d in (14,16,18,20,24,27,30):
        p=mp.findpoly(val,d,maxcoeff=10**40,maxsteps=200000)
        if p: print('derajat',d,'koefisien maks',max(abs(q) for q in p),p);break
    else: print('tak dikenali sampai derajat 30, koefisien 1e40')
