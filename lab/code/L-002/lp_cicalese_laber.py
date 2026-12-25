"""L-002: nilai LP penutup sertifikat (Cicalese-Laber 2011, Lema 4.1) lawan beta_k+1.
Untuk instance kecil: ambil realisasi acak, kumpulkan semua sertifikat minimal, selesaikan
min sum s(e) dengan s(P)>=1. Karena realisasi disampel, nilai yang diperoleh adalah BATAS BAWAH
nilai LP sebenarnya. LP>beta_k+1 berarti jalur LP mereka tidak langsung memberi Teorema 7."""
import random, itertools, sys
import numpy as np
from scipy.optimize import linprog
EPS=1e-6
def kruskal(n,E,w,r):
    p=list(range(n))
    def f(x):
        while p[x]!=x: x=p[x]
        return x
    c=0
    for i in sorted(range(len(E)),key=lambda i:w[i]):
        a,b=f(E[i][0]),f(E[i][1])
        if a!=b:
            p[a]=b;c+=1
            if c==r: return w[i]
    return None
def pasti(n,E,I,w,Q,k):
    r=n-k
    lo=[w[i] if i in Q else I[i][0]+EPS for i in range(len(E))]
    up=[w[i] if i in Q else I[i][1]-EPS for i in range(len(E))]
    a=kruskal(n,E,up,r); b=kruskal(n,E,lo,r+1)
    return a<b
def beta(n,E,k):
    best=0
    def konek(S):
        S=set(S);s=[next(iter(S))];v={s[0]}
        while s:
            x=s.pop()
            for a,b in E:
                for y in ((b,) if a==x else (a,) if b==x else ()):
                    if y in S and y not in v: v.add(y);s.append(y)
        return v==S
    for lab in itertools.product(range(k+1),repeat=n):
        if len(set(lab))!=k+1 or lab[0]!=0: continue
        P=[[v for v in range(n) if lab[v]==c] for c in range(k+1)]
        if not all(konek(x) for x in P): continue
        cnt={}
        for a,b in E:
            if lab[a]!=lab[b]: t=tuple(sorted((lab[a],lab[b])));cnt[t]=cnt.get(t,0)+1
        best=max([best]+list(cnt.values()))
    return best
def lp(n,E,I,k,sampel,rng):
    m=len(E); C=set()
    for _ in range(sampel):
        w=[rng.uniform(a,b) if rng.random()<.6 else (a+rng.random()*.1*(b-a) if rng.random()<.5 else b-rng.random()*.1*(b-a)) for a,b in I]
        ok=[]
        for s in range(m+1):
            for Q in itertools.combinations(range(m),s):
                Q=frozenset(Q)
                if any(q<=Q for q in ok): continue
                if pasti(n,E,I,w,Q,k): ok.append(Q)
        if ok and not ok[0]: return 0,None
        C|=set(ok)
    C=[c for c in C if not any(d<c for d in C)]
    A=np.zeros((len(C),m))
    for i,c in enumerate(C):
        for e in c: A[i,e]=-1
    r=linprog(np.ones(m),A_ub=A,b_ub=-np.ones(len(C)),bounds=(0,None))
    return r.fun,C
if __name__=="__main__":
    rng=random.Random(int(sys.argv[1]) if len(sys.argv)>1 else 1); N=int(sys.argv[2]) if len(sys.argv)>2 else 400
    maks=(-9,);lebih=0;tot=0;sama=0
    while tot<N:
        n=rng.randint(3,5); m=rng.randint(n-1,7)
        E=[(rng.randrange(i),i) for i in range(1,n)]
        while len(E)<m:
            a,b=rng.sample(range(n),2);E.append((min(a,b),max(a,b)))
        k=rng.randint(2,n-1)
        I=[]
        for _ in E:
            a=rng.randint(0,4);I.append((a,a+rng.randint(1,4)))
        v,C=lp(n,E,I,k,60,rng)
        if not C: continue
        tot+=1; b=beta(n,E,k); d=v-(b+1)
        if d>1e-7: lebih+=1
        if abs(d)<1e-7: sama+=1
        if d>maks[0]: maks=(d,v,b,n,k,E,I,sorted(map(sorted,C))); print(maks[:7],flush=True)
    print("instance",tot,"LP>beta+1:",lebih,"LP=beta+1:",sama); print(maks)
