"""Proposisi 11: digraf bipartit lengkap dua arah K_{m,m}. Titik LP layak d=1/2-e antarbagian, 1-2e di dalam bagian.
LP-PIVOT deterministik (kode lp_pivot_digraf.py) dan urutan acak sama-sama berbiaya 3m(m-1); OPT = m^2."""
import random, itertools
from lp_pivot_digraf import determ, cek, langkah, opt, lp
e=1e-4
for m in (2,3,5,8,12):
    n=2*m; P=[(i,j) for i in range(n) for j in range(n) if i!=j]
    A={(i,j) for i,j in P if (i<m)!=(j<m)}; d={p:(.5-e if p in A else 1-2*e) for p in P}
    assert all(d[i,k]<=d[i,j]+d[j,k]+1e-12 for i,j,k in itertools.permutations(range(n),3))
    L=sum(d[p] if p in A else 1-d[p] for p in P); b=cek(n,A,determ(n,A,d,4),False)
    V=frozenset(range(n)); st={}
    while V:
        p=random.choice(sorted(V)); st.update(langkah(p,V,d,st)); V-={p}
    o=opt(n,A,False) if m<=5 else None; l=lp(n,A,False)[0] if m<=5 else None
    print(f'm={m} biaya det={b} acak={cek(n,A,st,False)} rumus={3*m*(m-1)} titik LP={L:.3f} rasio={b/L:.3f} OPT={o} LP optimum={l}')
