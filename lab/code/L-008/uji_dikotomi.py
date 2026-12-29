"""L-008, sesi 2026-12-29 14.32 WIB.
(1) contoh penyangkal Teorema 2 versi 'tidak turun'; (2) tetapan wakil linear sentroid;
(3) median luas: setangkup, tak linear, melanggar kuasi-cekung juga pada segitiga;
(4) gadget segitiga untuk pohon merentang pada graf sederhana."""
import random, itertools, math, numpy as np, sympy as sp
from fractions import Fraction as Fr
from scipy.optimize import linprog
rng=random.Random(1); bad=0
h=lambda z:max(1-z,z-2,0)
for _ in range(20000):
    n=rng.randint(1,8); q=rng.choice([(10,30,30),(30,6,90)])
    P=[tuple(sorted((Fr(rng.randint(0,q[1]),q[0]),Fr(rng.randint(0,q[2]),q[0])))) for _ in range(n)]
    opt=min(h(sum(c)) for c in itertools.product(*P)); lo=z=sum(p[0] for p in P); K=[lo]
    for x,y in P:
        if y-x<=1: z+=y-x; K.append(z)
        else: K.append(lo+y-x)
    bad+=min(map(h,K))!=opt
print("1. h(sebaran), algoritma polinomial meleset:",bad,"dari 20000")
s=sp.symbols('s'); q=24*s**4-80*s**3+100*s**2-52*s+9
r=sp.nsolve(q,0.723,prec=30); ka=2*r-r*r; al=sp.Rational(1,3)
be,ga,de=(1-2*r+2*r*r)/3,(1-r*r)/3,ka/3; rho=1/ka
print("2. s,beta,gamma,delta,rho =",*[sp.N(t,10) for t in(r,be,ga,de,rho)])
print("   3beta<1:",3*be<1," 3rho beta<1:",3*rho*be<1," 3rho gamma<1:",3*rho*ga<1," kappa>3beta:",ka>3*be," 10s-6s^2-3>0:",10*r-6*r*r-3>0)
R=sp.symbols('R'); print("   polinom rho:",sp.factor(sp.resultant(q,R*(2*s-s**2)-1,s)))
N=400; g=np.linspace(0,1,N+1); B,Cc=np.meshgrid(g,g); m=(B<=Cc); B,Cc=B[m],Cc[m]
xb=(Cc**2+Cc+1-B**2)/(3*(Cc+1-B)); L=float(be)*B+float(ga)*Cc+float(de); t=xb/L
print("   kisi 1/400: min, maks x/L =",t.min(),t.max())
u=1/r-1; y=sp.sqrt(ka/((1-r)*(3*r-1))); b=2-y
x=lambda b,c:(c*c+c+1-b*b)/(3*(c+1-b))
l1=(1-b)*(1-u)/u; l2=(1-b)/u
print("   u,b =",sp.N(u,8),sp.N(b,8)," batas bawah dual:",sp.N((l1*x(0,0)+x(b,1))/(l2*x(0,u)+b*x(1,1)),12))
def med(p):
    a,b,c,d=map(float,p); A=(c+d-a-b)/4   # setengah luas
    if A==0: return a
    if (b-a)/2>=A: return a+math.sqrt(2*A*(b-a))
    if (d-c)/2>=A: return d-math.sqrt(2*A*(d-c))
    return b+A-(b-a)/2
for tri in(True,False):
    k1=k2=sm=0
    for _ in range(60000):
        P=[]
        for _ in range(2):
            v=sorted(rng.randint(0,12) for _ in range(4))
            if tri: v[2]=v[1]
            P.append(v)
        w=rng.randint(1,4); z=[(w*i+(5-w)*j)/5 for i,j in zip(*P)]
        f=[med(p) for p in P]; k1+=med(z)<min(f)-1e-9; k2+=med(z)>max(f)+1e-9
        sm+=abs(med([12-i for i in P[0][::-1]])-(12-f[0]))>1e-9
    print("3. median luas,","segitiga" if tri else "trapesium",": langgar kuasi-cekung",k1,"kuasi-cembung",k2,"setangkup gagal",sm)
# reduksi eksplisit untuk median pada segitiga tidak dicari; cukup saksi
ok=0
for _ in range(2000):
    a=rng.randint(1,50); p,q_,r_=Fr(3*a,2),Fr(-a,2),Fr(-a,2)
    ok+=sorted([p+q_,p+r_,q_+r_])==[-a,a,a]
print("4. gadget segitiga cocok:",ok,"dari 2000")
