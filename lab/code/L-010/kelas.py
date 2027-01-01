"""L-010: OWA-MCC eksak lewat kelas biaya. Pakar berbiaya sama boleh dianggap menjaga urutan opini
(pertukaran), jadi cukup mencoba susunan kelas pada n posisi, masing-masing satu LP."""
import numpy as np, itertools
from scipy.optimize import linprog
from scipy.sparse import csr_matrix

def patterns(counts):
    """semua barisan kelas dengan banyak unsur counts"""
    def rec(pos, rest):
        if len(rest)==1:
            yield {rest[0][0]: pos}; return
        (name,k),tail=rest[0],rest[1:]
        for s in itertools.combinations(pos,k):
            ss=set(s); q=tuple(p for p in pos if p not in ss)
            for d in rec(q,tail):
                d=dict(d); d[name]=s; yield d
    n=sum(k for _,k in counts)
    yield from rec(tuple(range(n)),counts)
def exact_cls(o,c,w,eps,ub=1.0):
    o=np.array(o,float); c=np.array(c,float); w=np.array(w,float); n=len(o)
    cls={}
    for k in sorted(range(n),key=lambda k:-o[k]): cls.setdefault(c[k],[]).append(k)
    cnt=[(name,len(v)) for name,v in cls.items()]; cnt.sort(key=lambda z:z[1])
    cnt=[(nm,k) for nm,k in cnt]
    A=np.zeros((2*n+n-1+2,2*n))
    for j in range(n):
        A[j,j]=1; A[j,n+j]=-1; A[n+j,j]=-1; A[n+j,n+j]=-1
    for j in range(n-1): A[2*n+j,j+1]=1; A[2*n+j,j]=-1
    A[3*n-1,:n]=-w; A[3*n-1,0]+=1; A[3*n,:n]=w; A[3*n,n-1]-=1
    As=csr_matrix(A); best=(np.inf,None,None); N=0
    for d in patterns(cnt):
        p=[0]*n
        for nm,pos in d.items():
            m=cls[nm]
            if isinstance(pos,tuple):
                for a,b in zip(pos,m): p[a]=b
        oo=o[p]; b=np.r_[oo,-oo,np.zeros(n-1),eps,eps]
        r=linprog(np.r_[np.zeros(n),c[p]],A_ub=As,b_ub=b,bounds=[(0,ub)]*n+[(0,None)]*n,method='highs'); N+=1
        if r.status==0 and r.fun<best[0]-1e-12: best=(r.fun,r.x[:n],p)
    return best+(N,)
