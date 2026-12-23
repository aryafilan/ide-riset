"""Perbaikan reduksi, aritmetika pecahan eksak.
(1) Teorema 1 dengan ambang bercelah: bila tidak ada subhimpunan berjumlah T,
    maks sum w^2/h <= 1/2-1/(4T). Diperiksa pada semua titik sudut.
(2) Teorema 6: Independent Set dengan titik ideal dari data, x di {0,1/2,1}.
(3) Identitas penanaman Matsui (Teorema 7)."""
import itertools, random
from fractions import Fraction as F
random.seed(5)
def t1(s,T):
    s=[v for v in s if v<=T]; n=len(s)
    if sum(s)<T: return None
    yes=any(sum(c)==T for k in range(n+1) for c in itertools.combinations(s,k))
    best=F(0)
    for r in range(n):
        O=s[:r]+s[r+1:]
        for b in itertools.product((0,1),repeat=n-1):
            rest=T-sum(x for x,y in zip(O,b) if y)
            if 0<=rest<=s[r]:
                v=sum((F(x,2*T) for x,y in zip(O,b) if y),F(0))+F(rest,2*T)**2/F(s[r],2*T)
                best=max(best,v)
    return yes,best
cnt=[0,0]
for _ in range(1500):
    s=[random.randint(1,20) for _ in range(random.randint(2,8))]; T=random.randint(1,max(1,sum(s)//2+2)); r=t1(s,T)
    if r is None: continue
    yes,b=r; assert (b==F(1,2)) if yes else (b<=F(1,2)-F(1,4*T)); cnt[yes]+=1
print("Teorema 1 bercelah: tidak/ya",cnt)
def build(n,E,k):
    H=F(1,2); N=k+n; X=[[H]*N]                                   # A
    X.append([F(1)]*k+[F(0)]*n)                                  # F
    for i,j in E:                                                # sisi: 1 di i,j; 0 di satu salinan
        r=[H]*N; r[k+i]=r[k+j]=F(1); r[0]=F(0); X.append(r)
    for j in range(n):                                           # pembentuk nilai 1 dan 0
        r=[F(0)]*N; r[k+j]=F(1); X.append(r)
    return X
def top(X,w):
    N=len(w); assert all(max(r[j] for r in X)==1 and min(r[j] for r in X)==0 for j in range(N))
    m=lambda r:sum(a*a*(2*x-1) for a,x in zip(w,r))               # >0 tepat ketika C>1/2
    return all(m(r)<=0 for r in X[1:])
c=[0,0]
for _ in range(500):
    n=random.randint(3,7);k=random.randint(2,n-1);E=[e for e in itertools.combinations(range(n),2) if random.random()<.45]
    X=build(n,E,k);a=F(1,2*k)
    ind=lambda T:all(not(i in T and j in T) for i,j in E)
    yes=any(ind(T) for T in itertools.combinations(range(n),k))
    got=any(top(X,[a]*k+[a if i in T else F(0) for i in range(n)]) for T in itertools.combinations(range(n),k))
    assert yes==got; c[yes]+=1
    for _ in range(20):                                           # titik tak biner harus gagal
        d=[random.randint(0,9) for _ in range(n)]
        if sum(d)==0: continue
        w=[F(v,2*sum(d)) for v in d]
        if max(w)<=a and any(v not in(0,a) for v in w): assert not top(X,[a]*k+w)
print("Teorema 6: tidak/ya",c)
for _ in range(1000):
    P0=F(3,10); p=F(random.randint(400,500),1000); Q=F(random.randint(380,480),1000)
    # margin: x_k=1:2P-p, x_k=1/2:4(p-P); x_i=1:Q
    m1,mh=2*P0-p,4*(p-P0); m0=1-m1-mh; assert min(m1,mh,m0)>=0
    ak=m1+mh/4; bk=mh/4+m0; assert ak==P0 and bk==1-2*p+P0
    assert ak*(1-Q)-Q*bk==P0-Q*(1+2*P0-2*p)
print("Teorema 7: identitas f=P0-Q(1+2P0-2p) cocok")
