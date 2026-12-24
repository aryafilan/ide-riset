"""L-003, Teorema 9: pemeriksaan eksak titik kritis Phi_3 dan polinomial nilai f_3.
Rumus Phi_3 (c_1=1) berasal dari basis_simbolik_f3.py."""
import sympy as sp, mpmath as mp
c1,c2,f=sp.symbols('c1 c2 f')   # c1=c_2/c_1, c2=c_3/c_1
Fs=sp.sympify('(c1 + c2 + 1)**2*(c1**2 + c1*c2 + 2*c1 + c2)/(c1**4 + 2*c1**3*c2 + 3*c1**3 + 2*c1**2*c2**2 + 5*c1**2*c2 + 4*c1**2 + c1*c2**3 + 4*c1*c2**2 + 5*c1*c2 + 2*c1 + c2**3 + c2**2 + c2)')
N,D=sp.fraction(sp.together(Fs))
g1=sp.diff(N,c1)*D-N*sp.diff(D,c1); g2=sp.diff(N,c2)*D-N*sp.diff(D,c2)
mp_=8*c1**3+5*c1**2-22*c1-16; C2=(40+9*c1-8*c1**2)/18
for g in (g1,g2): print('gradien mod polinomial minimum:',sp.rem(sp.expand(sp.numer(sp.together(g.subs(c2,C2)))),mp_,c1))
R=sp.resultant(sp.numer(sp.together((N-f*D).subs(c2,C2))).as_poly(c1).as_expr(),mp_,c1)
print('resultan:',sp.factor(R))
mp.mp.dps=40
t=max(r for r in sp.Poly(mp_,c1).nroots(n=40) if r.is_real)
print('t =',t,' c3/c1 =',C2.subs(c1,t).evalf(40),' Phi =',Fs.subs({c1:t,c2:C2.subs(c1,t)}).evalf(40))
print('akar kubik:',sp.Poly(128185*f**3-254309*f**2+90732*f+16384,f).nroots(n=30))
