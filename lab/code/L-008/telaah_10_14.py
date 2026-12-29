"""Telaah terpisah Proposisi 10 sampai 14 (L-008). Tidak memakai kode sesi lain.
Median dihitung dari definisi luas (bagi dua), bukan dari rumus tertutup."""
import random, sympy as sp
from fractions import Fraction as Fr
from math import sqrt
random.seed(2032)
def area_kiri(a,b,c,t):
    if t<=a: return 0.0
    if t<=b: return (t-a)**2/(2*(b-a)) if b>a else 0.0
    if t>=c: return (c-a)/2
    return (c-a)/2-(c-t)**2/(2*(c-b))
def med(a,b,c):
    lo,hi=a,c
    for _ in range(80):
        m=(lo+hi)/2
        if area_kiri(a,b,c,m)<(c-a)/4: lo=m
        else: hi=m
    return (lo+hi)/2
# P10
g=0
for _ in range(3000):
    k=random.uniform(1,50); t=random.uniform(-k/17,k/17)
    x=(k+9*t,2*k-8*t,10*k)
    g=max(g,abs(med(*x)-(10*k-6*sqrt(k*k-t*t))))
print("P10 galat terbesar rumus",g)
bad=0
for _ in range(400):
    n=random.randint(2,8); A=[random.randint(1,9) for _ in range(n)]; M=17*max(A); k=n*M
    sums={0}
    for a in A: sums={s+e for s in sums for e in(a,-a)}
    best=min(med(k+9*t,2*k-8*t,10*k) for t in sums)
    bad+=((0 in sums)!=(best<4*k+1e-7/1))and abs(best-4*k)>1e-9
print("P10 reduksi tak cocok",bad)
# P11
h=1-1/sqrt(2);q=1/(8*h);kap=4*(1+sqrt(4*sqrt(2)-5.5))/(10-3*sqrt(2));B=q*kap;G=h*kap;Al=1-B-G
lo,hi=9,0
for _ in range(60000):
    x=sorted(random.random()**random.choice([1,3]) for _ in range(3))
    if random.random()<.5:x[0]=0
    r=med(*x)/(Al*x[0]+B*x[1]+G*x[2]); lo=min(lo,r);hi=max(hi,r)
print("P11 rentang m/L",lo,hi,"1/kappa",1/kap,"alpha",Al)
# P13
a,b,c,d,u=sp.symbols('a b c d u',positive=True)
print("P13 identitas",sp.simplify((u+b)*(u+4*b)/(u+2*b)-(u+3*b-2*b**2/(u+2*b))))
def P(x):
    a,b,c,d=map(Fr,x); X=(c*c+c*d+d*d-a*a-a*b-b*b)/(3*(c+d-a-b)); return X*(a+2*b+2*c+d)/(3*(a+b+c+d))
x,y=(4,5,5,7),(2,5,6,8); z=[Fr(2,3)*p+Fr(1,3)*q_ for p,q_ in zip(x,y)]
print("P13 saksi",P(z),P(x),P(y),P(z)<min(P(x),P(y)))
X=(c*c+c*d+d*d-a*a-a*b-b*b)/(3*(c+d-a-b)); e=a+d;w=b+c;Q=X*(e+2*w)/(e+w)
D=sum(sp.diff(Q,v) for v in(a,b,c,d))
print("P13 turunan",sp.simplify(D-((e+2*w)*(e+w)+2*X*(e-w))/(e+w)**2))
# P14
M=sp.Matrix([[4,3,2],[3,12,3],[2,3,4]]); print("P14 minor",[M[:i,:i].det() for i in(1,2,3)])
T=(a**2+2*a*b+3*b**2)/(2*(a+2*b)); H=sp.hessian(T,(a,b)); print("P14 Hessian",sp.factor(H[0,0]),sp.simplify(H.det()))
