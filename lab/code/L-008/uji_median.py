"""L-008, sesi 2026-12-29 17.32 WIB.
(1) reduksi bulat eksplisit untuk median luas pada segitiga; (2) harga linearisasi median;
(3) indeks rata-rata -/+ k simpangan baku potongan-alfa: cekung/cembung; (4) L negatif merusak Dijkstra."""
import random, math, itertools, heapq
import numpy as np, sympy as sp
from fractions import Fraction as Fr
from scipy.optimize import linprog
rng=random.Random(5)
def le_med(a,b,c,x):            # median(a,b,c) <= x, eksak
    if x<a: return False
    if x>=c: return True
    if c==a: return x>=a
    G=(x-a)**2/Fr((b-a)*(c-a)) if x<=b and b>a else 1-(c-x)**2/Fr((c-b)*(c-a))
    return G>=Fr(1,2)
ya=tidak=salah=0
for _ in range(600):
    n=rng.randint(1,9); a=[rng.randint(1,12) for _ in range(n)]
    if rng.random()<.5: a=[2*x for x in a]
    M=17*max(a); p=(1,2,10); v=(9,-8,0); W=[]
    for x in a:
        e=[tuple(M*p[i]+s*x*v[i] for i in range(3)) for s in(1,-1)]
        assert all(0<t[0]<=t[1]<=t[2] for t in e); W.append(e)
    opt=any(le_med(*[sum(t[i] for t in c) for i in range(3)],4*n*M) for c in itertools.product(*W))
    part=any(sum(s*x for s,x in zip(z,a))==0 for z in itertools.product((1,-1),repeat=n))
    ya+=part; tidak+=not part; salah+=opt!=part
print("1. reduksi median segitiga: ya",ya,"tidak",tidak,"salah",salah)
def med(b,c):
    A=(c+1-b)/4
    if A<1e-12: return 1.
    if b/2>=A: return math.sqrt(2*A*b)
    if (1-c)/2>=A: return 1-math.sqrt(2*A*(1-c))
    return A+b/2
def best(pts):
    P=np.array([[b,c,1] for b,c in pts]); m=np.array([med(*q) for q in pts])
    r=linprog([0,0,0,-1],np.r_[np.c_[P,0*m],np.c_[-P,m]],np.r_[m,0*m],bounds=[(None,None)]*4,method='highs')
    return 1/r.x[3]
h=1-1/sp.sqrt(2); k=1/(8*h); ka=(1+sp.sqrt(1-4*h*(h+k)))/(2*(h+k)); be=k*ka; ga=h*ka
br=12-8*sp.sqrt(2); bl=1-1/(8*be**2); th=bl/br; m=lambda b:sp.sqrt(b/2) if b>=sp.Rational(1,2) else 1-sp.sqrt((1-b)/2)
print("2. segitiga: rho =",sp.N(1/ka,12)," alfa,beta,gamma =",*[sp.N(t,8) for t in(1-be-ga,be,ga)],
      " b_l,b_r =",sp.N(bl,8),sp.N(br,8)," batas bawah =",sp.N(((1-th)*m(0)+th*m(br))/m(bl),12))
N=4000; g=np.linspace(0,1,N+1); t=np.array([med(x,x) for x in g])/(float(be)*g+float(ga)); print("   kisi 1/4000: min, maks =",t.min(),t.max())
print("   LP segitiga 1/2000:",best([(i/2000,)*2 for i in range(2001)])," LP trapesium 1/80:",best([(i/80,j/80) for i in range(81) for j in range(i,81)]))
# potongan-alfa: nilai a+s(b-a) atau c-s(c-b), s,sisi seragam; simpangan baku = norma bentuk linear
def f(p,k):
    a,b,c=p; mu=(a+2*b+c)/4; e2=((a*a+a*b+b*b)+(c*c+c*b+b*b))/6
    return mu+k*math.sqrt(max(e2-mu*mu,0))
for kk in(-.2,.2):
    lo=hi=mono=0
    for _ in range(60000):
        x,y=[sorted(rng.uniform(0,9) for _ in range(3)) for _ in 'ab']; w=rng.random(); z=[w*i+(1-w)*j for i,j in zip(x,y)]
        d=f(z,kk)-w*f(x,kk)-(1-w)*f(y,kk); lo+=d<-1e-9; hi+=d>1e-9
        i=rng.randrange(3); u=x[:]; u[i]+=.5*(((x+[99])[i+1])-x[i]); mono+=f(u,kk)<f(x,kk)-1e-9
    print("3. k =",kk,": di bawah tali busur",lo," di atas",hi," tidak monoton per komponen",mono)
L=lambda p:3*p[1]-p[0]-p[2]
print("4. L(0,0,1) =",L((0,0,1)),"dengan L(1,1,1) =",L((1,1,1)))
