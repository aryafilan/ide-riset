"""L-004, telaah 2026-12-25 08.32 WIB: harga eksak konstruksi batas bawah Teorema 1.
V = prod_{i=1}^m [a^i]; pada G_j, p~q bila p_i != q_i untuk semua i >= j.
Model SAT umum untuk pewarnaan tersarang m taraf dengan banyak warna k_1..k_m.
Catatan: interupsi lewat threading.Timer tidak bekerja pada Cadical153 (muncul
pengecualian pada utas pewaktu), sehingga batas waktu per kasus tidak berlaku.
Hasil 2026-12-25: semua kandidat r < 9/4 UNSAT, r = 3 SAT; lihat catatan L-004."""
from pysat.solvers import Cadical153
from pysat.card import CardEnc, EncType
import itertools, random, sys
from fractions import Fraction

def layak(V, adj, k, limit=None):
    """adj[j]: himpunan pasangan (u,v) indeks, u<v, sisi G_{j+1}. k: daftar banyak warna."""
    m=len(k); cnt=itertools.count(1); n=len(V)
    x=[{(v,c):next(cnt) for v in range(n) for c in range(k[j])} for j in range(m)]
    y=[None]+[{(c,d):next(cnt) for c in range(k[j]) for d in range(k[j-1])} for j in range(1,m)]
    s=Cadical153()
    for j in range(m):
        for v in range(n):
            s.add_clause([x[j][v,c] for c in range(k[j])])
        for (u,v) in adj[j]:
            for c in range(k[j]): s.add_clause([-x[j][u,c],-x[j][v,c]])
        if j>0:
            for c in range(k[j]):
                s.add_clause([y[j][c,d] for d in range(k[j-1])])
                for d,e in itertools.combinations(range(k[j-1]),2): s.add_clause([-y[j][c,d],-y[j][c,e]])
                for v in range(n):
                    for d in range(k[j-1]): s.add_clause([-x[j][v,c],-y[j][c,d],x[j-1][v,d]])
    # pemecah simetri: induk warna taraf j tidak turun menurut indeks warna,
    # dan titik 0 berwarna 0 pada setiap taraf (keduanya selaras)
    for j in range(1,m):
        for c in range(k[j]-1):
            for d in range(k[j-1]):
                for e in range(d):
                    s.add_clause([-y[j][c,d],-y[j][c+1,e]])
    for j in range(m): s.add_clause([x[j][0,0]])
    if limit:
        import threading
        t=threading.Timer(limit, s.interrupt); t.start()
        r=s.solve_limited(expect_interrupt=True); t.cancel()
    else:
        r=s.solve()
    s.delete(); return r

def konstruksi(a,m):
    V=list(itertools.product(*[range(a**i) for i in range(1,m+1)]))
    adj=[]
    for j in range(m):  # taraf j+1, koordinat indeks >= j
        E=[(u,v) for u,v in itertools.combinations(range(len(V)),2)
           if all(V[u][i]!=V[v][i] for i in range(j,m))]
        adj.append(E)
    return V,adj

def harga(V,adj,chi,rmax):
    cand=sorted({Fraction(t,c) for c in chi for t in range(c, int(rmax*c)+1)})
    for r in cand:
        if r<1: continue
        k=[int(r*c) for c in chi]
        import time; t0=time.time()
        res=layak(V,adj,k,limit=300)
        print("  r",r,"k",k,"->",res,"(%.0fs)"%(time.time()-t0),flush=True)
        if res: return r,k
    return None

if __name__=="__main__":
    a,m=2,3
    V,adj=konstruksi(a,m); chi=[a**j for j in range(1,m+1)]
    print("konstruksi",(a,m),"|V|",len(V),"chi",chi,"batas atas chi_m^(1-1/m)=",chi[-1]**(1-1/m),flush=True)
    print("harga eksak:",harga(V,adj,chi,4),flush=True)
