"""L-004: apakah pohon label yang lolos syarat pasangan juga cukup untuk SEMUA klaster bertingkat?
Untuk barisan D dan pohon label, enumerasi semua pohon klaster (multiset) dan uji dengan SAT."""
import itertools, sys
from fractions import Fraction as F
from pysat.solvers import Cadical153
from pohon_label import ada, harga
def bagi(n,mx):
    if n==0: yield (); return
    for x in range(min(n,mx),0,-1):
        for r in bagi(n-x,x): yield (x,)+r
from functools import lru_cache
def pohon(D):
    @lru_cache(None)
    def T(l,s):  # semua klaster taraf l berukuran s
        if l==0: return [s]
        out=[]
        for p in bagi(s,D[l-1]):
            grup=[(x,len(list(g))) for x,g in itertools.groupby(p)]
            for pil in itertools.product(*[list(itertools.combinations_with_replacement(range(len(T(l-1,x))),c)) for x,c in grup]):
                out.append(tuple(T(l-1,x)[i] for (x,_),ii in zip(grup,pil) for i in ii))
        return out
    return T(len(D)-1,D[-1])
def daun(t,l,pref=()):
    if l==0:
        for _ in range(t): yield pref
    else:
        for i,c in enumerate(t): yield from daun(c,l-1,pref+(i,))
def uji(D,tree):
    m=len(D); gagal=[];tot=0
    for t in pohon(D):
        tot+=1
        L=list(daun(t,m-1)); X=lambda i,c:i*len(tree)+c+1
        s=Cadical153()
        for i in range(len(L)): s.add_clause([X(i,c) for c in range(len(tree))])
        for i,j in itertools.combinations(range(len(L)),2):
            # taraf terkecil tempat i,j seklaster
            k=0
            while k<m-1 and L[i][k]==L[j][k]: k+=1
            l0=m-1-k   # seklaster pada taraf l0..m-1
            for c in range(len(tree)):
                for d in range(len(tree)):
                    if tree[c][l0]==tree[d][l0]: s.add_clause([-X(i,c),-X(j,d)])
        if not s.solve(): gagal.append(t)
        s.delete()
    return tot,gagal
if __name__=="__main__":
    for D in [(2,3,6),(3,4,8,9),(2,3,5,10),(1,2,3,4,5,6),(1,2,3,4,5,6,7,8)]:
        R=harga(D)[0]; tr=ada(D,R)[0]
        tot,g=uji(D,tr); print(D,R,"pohon klaster",tot,"gagal",len(g),g[:2],flush=True)
