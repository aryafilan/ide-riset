"""L-004, Teorema 2: batas (k1,k2) pada graf terburuk dua taraf.
Titik (i,j) di [a]x[n]; G1: i,j keduanya berbeda; G2: j berbeda.
Untuk tiap k1, cari k2 terkecil lewat SAT dan bandingkan dengan rumus."""
from pysat.solvers import Cadical153
import itertools, sys
def layak(a,n,k1,k2):
    if k2<n: return False  # chi(G2)=n
    V=list(itertools.product(range(a),range(n))); cnt=itertools.count(1)
    x={(v,c):next(cnt) for v in V for c in range(k2)}     # warna taraf 2
    y={(c,d):next(cnt) for c in range(k2) for d in range(k1)}  # kelas taraf 2 -> taraf 1
    z={(v,d):next(cnt) for v in V for d in range(k1)}
    s=Cadical153()
    for v in V: s.add_clause([x[v,c] for c in range(k2)])
    for c in range(k2):
        s.add_clause([y[c,d] for d in range(k1)])
        for d,e in itertools.combinations(range(k1),2): s.add_clause([-y[c,d],-y[c,e]])
        for v in V:
            for d in range(k1): s.add_clause([-x[v,c],-y[c,d],z[v,d]])
    for v,w in itertools.combinations(V,2):
        if v[1]!=w[1]:
            for c in range(k2): s.add_clause([-x[v,c],-x[w,c]])
            if v[0]!=w[0]:
                for d in range(k1): s.add_clause([-z[v,d],-z[w,d]])
    # simetri: baris-diagonal pertama memakai warna taraf 2 berbeda
    for j in range(n): s.add_clause([x[(0,j),j]])
    return s.solve()
def rumus(a,n,k1):
    if k1>=n: return n
    t=k1-a
    return t+a*(n-t)
if __name__=="__main__":
    for a,n in [(2,3),(2,4),(2,5),(3,4),(3,5)]:
        for k1 in range(a,n+1):
            r=rumus(a,n,k1)
            ok=layak(a,n,k1,r); kurang=layak(a,n,k1,r-1)
            print(a,n,"k1",k1,"rumus k2",r,"layak",ok,"r-1 layak",kurang,flush=True)
            assert ok and not kurang
