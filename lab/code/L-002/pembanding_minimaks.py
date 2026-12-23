"""L-002: pembanding bebas untuk minimaks_halus.c; kepastian diuji dari semua partisi menurut definisi.
Kompilasi minimaks_halus.c lebih dahulu di folder ini."""
import os,sys,random,subprocess,itertools
D=os.path.dirname(os.path.abspath(__file__))
from functools import lru_cache
from fractions import Fraction as F
sys.path.insert(0,D)
from struktur_partisi import comps,partitions
def rat(n,E,iv,k,L):
    m=len(E);unc=[i for i in range(m) if iv[i][0]<iv[i][1]]
    eps=F(1,10**6)
    vals={i:[c+F(j,L+1)+i*eps for c in range(*iv[i]) for j in range(1,L+1)] for i in unc}
    Ps=[P for P in partitions(n) if len(set(P))==k]
    @lru_cache(None)
    def cert(st):
        d=dict(st);lo=[];up=[]
        for i in range(m):
            if i in d: lo.append(d[i]);up.append(d[i])
            elif iv[i][0]==iv[i][1]: lo.append(iv[i][0]+i*eps);up.append(lo[-1])
            else: lo.append(iv[i][0]+F(1,1000));up.append(iv[i][1]-F(1,1000))
        for P in Ps:
            c=[i for i in range(m) if P[E[i][0]]!=P[E[i][1]]];t=min((lo[i] for i in c),default=99)
            if len(set(comps(n,[E[i] for i in range(m) if i not in c and up[i]<t])))==k:return True
        return False
    @lru_cache(None)
    def opt(st):
        return next(r for r in range(len(st)+1) if any(cert(S) for S in itertools.combinations(st,r)))
    @lru_cache(None)
    def mo(st):
        fr=[i for i in unc if i not in dict(st)]
        return opt(st) if not fr else min(mo(tuple(sorted(st+((fr[0],v),)))) for v in vals[fr[0]])
    if cert(()):return F(1)
    @lru_cache(None)
    def f(st):
        if cert(st):return F(len(st),mo(st))
        d=dict(st);return min(max(f(tuple(sorted(st+((i,v),)))) for v in vals[i]) for i in unc if i not in d)
    return f(())
random.seed(5);bad=N=nt=0
while N<400:
    n=random.randint(3,4);m=random.randint(n-1,5);E=[tuple(random.sample(range(n),2)) for _ in range(m)]
    if len(set(comps(n,E)))>1:continue
    U=min(3,m);iv=[tuple(sorted(random.sample(range(4),2))) if i<U else (random.randint(0,3),)*2 for i in range(m)]
    k=random.randint(2,n-1);L=random.choice([1,2])
    a=subprocess.run([os.path.join(D,'minimaks_halus'),'satu',*map(str,[n,k,L,m]),*[str(x) for e,i in zip(E,iv) for x in (*e,*i)]],capture_output=True,text=True).stdout
    r=float(a.split()[1]);q=float(rat(n,E,iv,k,L));N+=1;nt+=q>1;bad+=abs(r-q)>1e-3
print('pembanding',N,'tak trivial',nt,'beda',bad)
