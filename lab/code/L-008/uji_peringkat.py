"""L-008. (1) identitas reduksi sentroid; (2) reduksi Partition pada tiga struktur kecil;
(3) klasifikasi indeks: cari pelanggaran kuasi-cekung / linear dengan rasional eksak;
(4) mutu wakil linear L=(2a+b+c+2d)/6 untuk sentroid."""
import random, itertools, sympy as sp
from fractions import Fraction as Fr
import networkx as nx
def D(x): return x[2]+x[3]-x[0]-x[1]
def sen(x):
    a,b,c,d=x
    return Fr(a) if D(x)==0 else Fr(c*c+c*d+d*d-a*a-a*b-b*b)/(3*Fr(D(x)))
def yb(x): return Fr(1,2) if D(x)==0 else Fr(1,3)*(1+Fr(x[2]-x[1])/Fr(D(x)))
def var(x):  # varians sebaran seragam di bawah kurva, trapesium = campuran; dihitung lewat momen
    a,b,c,d=map(Fr,x)
    if d==a: return Fr(0)
    A=(c+d-a-b)/2; m2=Fr(0)
    if b>a: h=b-a; m2+=h*(a*a/2+2*a*h/3+h*h/4)
    m2+=(c**3-b**3)/3
    if d>c: h=d-c; m2+=h*(d*d/2-2*d*h/3+h*h/4)
    return m2/A-sen(x)**2
def add(*xs): return tuple(sum(t) for t in zip(*xs))
k,t=sp.symbols('k t',positive=True)
p=(2,3,4,7); v=(-1,-1,-7,5)
s=lambda x:(x[2]**2+x[2]*x[3]+x[3]**2-x[0]**2-x[0]*x[1]-x[1]**2)/(3*(x[2]+x[3]-x[0]-x[1]))
print("1. sentroid(k p+t v) - k sentroid(p) =",sp.simplify(s([k*a+t*b for a,b in zip(p,v)])-k*s([sp.Integer(a) for a in p])))
rng=random.Random(8); ya=tdk=0
for _ in range(400):
    n=rng.randint(2,8); a=[rng.randint(1,12) for _ in range(n)]
    if sum(a)%2: a[0]+=1
    M=6*max(a); it=[[tuple(M*q+e*ai*w for q,w in zip(p,v)) for e in(1,-1)] for ai in a]
    assert all(0<=x[0]<=x[1]<=x[2]<=x[3] for r in it for x in r)
    best=min(sen(add(*c)) for c in itertools.product(*it))
    part=any(2*sum(c)==sum(a) for r in range(n+1) for c in itertools.combinations(a,r))
    assert (best<=n*M*sen(p))==part; ya+=part; tdk+=not part
print("2. Partition:",ya,"ya,",tdk,"tidak; semua cocok")
rt=lambda q:sp.sqrt(sp.Rational(q.numerator,q.denominator))
idx={ # urutan saja yang penting; Cheng dikuadratkan
 'rata-rata bertingkat (a+2b+2c+d)/6':lambda x:Fr(x[0]+2*x[1]+2*x[2]+x[3],6),
 'sentroid x':sen,'Chu-Tsao x*y':lambda x:sen(x)*yb(x),'Cheng x^2+y^2':lambda x:sen(x)**2+yb(x)**2,
 'sentroid+simpangan (apung)':lambda x:float(sen(x))+float(var(x))**.5}
def acak(tri,K=12):
    x=sorted(rng.randint(1,K) for _ in range(4))
    if tri: x[2]=x[1]; x.sort()
    return tuple(x)
print("3. banyak saksi dari 60000 ruas acak (cekung: nilai tengah < min ujung; cembung: > maks)")
for tri in(True,False):
    for nm,f in idx.items():
        q1=q2=0
        for _ in range(60000):
            x,y=acak(tri),acak(tri); m=rng.randint(1,4); z=tuple(m*i+(5-m)*j for i,j in zip(x,y))
            z=tuple(Fr(i,5) for i in z); e=1e-9 if 'apung' in nm else 0
            u,w,g=f(x),f(y),f(z); q1+=g<min(u,w)-e; q2+=g>max(u,w)+e
        print("  ","segitiga " if tri else "trapesium",nm,": langgar kuasi-cekung",q1,", langgar kuasi-cembung",q2)
lo,hi=9,0
for K in(40,):
    for a in range(0,K+1):
        for b in range(a,K+1):
            for c in range(b,K+1):
                for d in range(max(c,1),K+1) if False else (K,):   # homogen: d=K
                    x=(a,b,c,d); r=sen(x)/Fr(2*a+b+c+2*d,6)
                    if r<lo: lo,xl=r,x
                    if r>hi: hi,xh=r,x
print("4. sentroid/L pada kisi 1/40: min",float(lo),xl,"maks",float(hi),xh,"rasio",float(hi/lo))
w=0; tot=0; salah1=salah2=0
def pohon(G,key):
    H=nx.MultiGraph(); 
    for i,(u,z,x) in enumerate(G): H.add_edge(u,z,key=i,weight=float(key(x)))
    return add(*[G[k][2] for _,_,k in nx.minimum_spanning_edges(H,keys=True,data=False)])
for _ in range(300):
    n=5; G=[(i,j,acak(False,9)) for i in range(n) for j in range(i)]
    best=None
    for c in itertools.combinations(G,n-1):
        H=nx.Graph([(u,z) for u,z,_ in c])
        if len(H)==n and nx.is_connected(H):
            q=sen(add(*[x for *_,x in c])); best=q if best is None else min(best,q)
    r1=sen(pohon(G,sen))/best; r2=sen(pohon(G,lambda x:Fr(2*x[0]+x[1]+x[2]+2*x[3],6)))/best
    salah1+=r1>1; salah2+=r2>1; w=max(w,r1); tot=max(tot,r2)
print("5. K5 acak, 300: Kruskal menurut sentroid tak optimum",salah1,"(rasio maks %.4f)"%w,"; menurut L",salah2,"(%.4f)"%tot)
