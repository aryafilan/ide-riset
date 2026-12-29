"""Telaah Teorema 17: semua ketaksamaan satu peubah dibuktikan eksak dengan barisan Sturm.
Dari (dagger), 2q^2+(1+4f)q+3f-2=0, jadi f=(2-q-2q^2)/(4q+3) rasional dalam q."""
from sympy import *
q=symbols('q'); f=(2-q-2*q**2)/(4*q+3); rho=1+2*q; th=1-f-q; c=(1-2*f)/(2*(1-f))
w=(2*(f+q)+th/(1-f))/(2*f+2*q*c)
f1=(5-sqrt(17))/4; q0=(sqrt(17)-1)/4                      # f->0 berarti q->q0
q1=simplify((sqrt(17-16*f1+16*f1**2)-1-4*f1)/4)
print("q pada f1:",N(q1),"; f'(q)<0:",factor(diff(f,q)))
lo,hi=Rational(floor(q1*10**6),10**6),Rational(ceiling(q0*10**6),10**6)
def positif(nama,e,a=lo,b=hi):
    n,d=fraction(together(e))
    for p in(n,d):
        p=Poly(expand(p),q); assert p.count_roots(a,b)==0,(nama,p.nroots())
    v=e.subs(q,(a+b)/2); assert v>0; print("terbukti > 0 pada [%s, %s]: %s"%(N(a,7),N(b,7),nama))
positif("theta",th); positif("q-theta",q-th); positif("q-1/2+f",q-Rational(1,2)+f)
positif("rho-2+f",rho-2+f); positif("1-f-q",1-f-q); positif("c*rho^2-1",c*rho**2-1)
positif("2.31-omega",Rational(231,100)-w); positif("1-f>q (G/(f+qp) naik)",1-f-q)
n,d=fraction(together(w-rho)); P=Poly(expand(n),q); print("omega-rho, pembilang:",factor(P.as_expr()))
print("banyak akar pada selang:",P.count_roots(lo,hi)); r=[x for x in P.nroots(n=20) if im(x)==0 and lo<=re(x)<=hi][0]
print("q di f0:",r,"; f0 =",f.subs(q,r)); 
assert (w-rho).subs(q,hi-Rational(1,1000))<0<(w-rho).subs(q,lo)
assert Poly(expand(d),q).count_roots(lo,hi)==0
print("omega<=rho tepat pada (0,f0] di dalam (0,f1]")
