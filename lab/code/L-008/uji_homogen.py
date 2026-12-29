"""L-008, 2026-12-29 (naskah dari pemilik). Proposisi 14: indeks homogen, cembung, taklinear pada segitiga.
D^2: jarak Tran-Duckstein ke nol menurut Facchinetti-Ghiselli Ricci (2004); G1: sentroid diperumum f(x)=x, lambda=1/2. Eksak."""
import random
import sympy as s
from fractions import Fraction as Fr
Q=s.Matrix([[4,3,2],[3,12,3],[2,3,4]]); print("minor utama 36D^2:",[Q[:k,:k].det() for k in(1,2,3)])
x,a,b=s.symbols('x a b',positive=True)
T=s.simplify(s.integrate(x*x*(x-a),(x,a,b))/s.integrate(x*(x-a),(x,a,b)))
print("T(a,b) =",s.factor(T)," selisih dengan 3b^2/(2S)-b+S/2, S=a+2b:",s.simplify(T-(3*b*b/(2*(a+2*b))-b+(a+2*b)/2)))
r=random.Random(3)
def D2(p): a,b,c=p; return 4*a*a+12*b*b+4*c*c+4*a*c+6*a*b+6*b*c
t=lambda a,b:(3*b*b+2*a*b+a*a)/(2*(2*b+a)) if (a or b) else Fr(0)
def G1(p): a,b,c=p; return (t(c,b)+t(a,b))/2
for n,F in(("36D^2",D2),("G1",G1)):
    qc=qv=m=0
    for _ in range(40000):
        p,q=[[Fr(v) for v in sorted(r.randint(0,12) for _ in range(3))] for _ in 'ab']; w=Fr(r.randint(1,5),6)
        z=[w*i+(1-w)*j for i,j in zip(p,q)]; qc+=F(z)<min(F(p),F(q)); qv+=F(z)>max(F(p),F(q)); m+=F([v+Fr(1,50) for v in p])<=F(p)
    print(n,": langgar kuasi-cekung",qc,"kuasi-cembung",qv,"tidak naik saat digeser",m,"dari 40000")
