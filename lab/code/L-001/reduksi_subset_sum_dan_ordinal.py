import random, itertools, numpy as np
from fractions import Fraction as F
rnd=random.Random(1)
# F(u)= (a_i.u)(b_k.u)-(a_k.u)(b_i.u); i>=k iff F>=0 ; a=x^2,b=(1-x)^2, u=w^2
def dot(p,u): return sum(s*t for s,t in zip(p,u))
def forms(x): return [v*v for v in x],[(1-v)**2 for v in x]
# 1. reduksi SUBSET SUM: maks sum w_j^2 c_j, 0<=w_j<=h_j, sum w = 1-beta; x_i=1/2
def vmax(hs,cs,tot):
    # maks fungsi konveks terpisah: titik ekstrem, maksimal satu koordinat pecahan
    best=None;n=len(hs)
    for f in range(n):
        o=[j for j in range(n) if j!=f]
        for S in itertools.product((0,1),repeat=n-1):
            r=tot-sum(hs[j] for j,s in zip(o,S) if s)
            if 0<=r<=hs[f]:
                v=cs[f]*r*r+sum(cs[j]*hs[j]**2 for j,s in zip(o,S) if s)
                best=v if best is None else max(best,v)
    return best
ok=0;yes=0;tot=0
for _ in range(1500):
    n=rnd.randint(2,8); s=[rnd.randint(1,25) for _ in range(n)]; T=rnd.randint(min(s),sum(s)); s=[a for a in s if a<=T] or [T]; n=len(s)
    if sum(s)<T: continue
    beta=F(1,2); sc=F(1,2)/T            # bobot kriteria 1..n berjumlah 1/2
    hs=[a*sc for a in s]
    m=min(s); cs=[F(m,a) for a in s]     # c_j proporsional 1/h_j, <=1
    # target: sum c_j w_j^2 >= m*sc*(1/2)  <-> sum w_j^2/h_j>=1/2 ; c0*beta^2 = -target
    target=m*sc*F(1,2); c0=-target/beta**2
    assert -1<=c0<0
    xk=[(1+c0)/2]+[(1+c)/2 for c in cs]; assert all(0<=v<=1 for v in xk)
    ss=any(sum(c)==T for r in range(n+1) for c in itertools.combinations(s,r))
    got=vmax(hs,cs,F(1,2))+c0*beta**2>=0
    ok+=ss==got; yes+=ss; tot+=1
print("reduksi cocok",ok,"dari",tot,"; ya:",yes)
# 2. bobot ordinal: pembangkit e1+..+ej. cek cukup pembangkit saja?
def ord_gen(x): 
    return [sum(x[:j+1]) for j in range(len(x))]
def minpair(A,B,C,D):
    # F pada kerucut dgn koordinat lam>=0: bentuk kuadrat; nilai min tanda via pasangan
    n=len(A);bad1=any(A[j]*D[j]-C[j]*B[j]<0 for j in range(n)); bad2=False
    for p in range(n):
        for q in range(p+1,n):
            dp=A[p]*D[p]-C[p]*B[p]; dq=A[q]*D[q]-C[q]*B[q]
            m=A[p]*D[q]+A[q]*D[p]-C[p]*B[q]-C[q]*B[p]
            if dp<0 or dq<0 or (m<0 and m*m>4*dp*dq): bad2=True
    return bad1,bad2
cnt=[0,0,0];ex=None;mis=0;np.random.seed(0)
for t in range(60000):
    n=rnd.choice((2,3,4,5)); xi=[F(rnd.randint(0,10),10) for _ in range(n)]; xk=[F(rnd.randint(0,10),10) for _ in range(n)]
    ai,bi=map(ord_gen,forms(xi)); ak,bk=map(ord_gen,forms(xk))
    b1,b2=minpair(ai,bi,ak,bk); cnt[0]+=1; cnt[1]+=not b1; cnt[2]+=not b2
    if (not b1) and b2 and (ex is None or n<len(ex[0])): ex=(xi,xk)
    if t<4000:
        L=np.random.exponential(size=(3000,n))**3; L/=L.sum(1,keepdims=True)
        fa=lambda z:L@np.array([float(v) for v in z])
        neg=(fa(ai)*fa(bk)-fa(ak)*fa(bi)).min()<-1e-9
        if neg and not b2: mis+=1
print("ordinal: total, lolos pembangkit, lolos pasangan",cnt,"contoh perlu pasangan",ex and [[str(v) for v in e] for e in ex],"pelanggaran sampel",mis)
# 3. seberapa sering selang kedekatan terpisah gagal memutuskan padahal dominasi berlaku (ordinal)
for n in (3,4,5,6,8,10):
    N=20000;dom=par=sep=0
    for _ in range(N):
        xi=np.random.rand(n);xk=np.random.rand(n)
        ai,bi=np.cumsum(xi**2),np.cumsum((1-xi)**2);ak,bk=np.cumsum(xk**2),np.cumsum((1-xk)**2)
        d1=not minpair(ai,bi,ak,bk)[1]; d2=not minpair(ak,bk,ai,bi)[1]
        ri,rk=ai/bi,ak/bk
        dom+=d1 or d2; sep+=ri.min()>=rk.max() or rk.min()>=ri.max(); par+=(xi>=xk).all() or (xk>=xi).all()
    print(n,"dominasi eksak",dom/N,"selang terpisah",sep/N,"Pareto",par/N)
