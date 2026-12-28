"""Telaah terpisah Teorema 7, 8, dan Akibat 10 (bilangan bulat, tanpa solver dan tanpa kode lama).
Titik LP layak dibuat langsung sebagai quasi-metrik bernilai k/12 (lintasan terpendek), bukan optimum LP.
Semua keadaan yang terjangkau (semua urutan pivot) diperiksa: biaya dan suku LP per keadaan, invarian (a),
ketiadaan pertentangan, sifat transitif, dan antisimetri."""
import itertools, random, sys
from fractions import Fraction as F
Q=12
def tutup(n,d):
    for k in range(n):
        for i in range(n):
            for j in range(n):
                if i!=j and i!=k and j!=k: d[i,j]=min(d[i,j],d[i,k]+d[k,j])
    return d
def layak(n,mode,rnd):
    P=list(itertools.permutations(range(n),2))
    nilai=rnd.choice([[0,3,5,6,7,9,12],[5,6,10,11,12],[5,5,5,10,12],list(range(13))])
    d=tutup(n,{p:rnd.choice(nilai) for p in P})
    if mode=='parsial' and any(d[i,j]+d[j,i]<Q for i,j in P): return None
    return d
def jalan(n,d,A,rho,mode):
    V0=tuple(range(n)); lihat={}; maks=F(0)
    tumpuk=[(V0,())]
    while tumpuk:
        V,s=tumpuk.pop()
        if (V,s) in lihat: continue
        lihat[V,s]=1; st=dict(s)
        if not V:
            G={e for e,v in st.items() if v}
            assert all(i==k or (i,k) in G for i,j in G for a,k in G if a==j),'transitif'
            if mode=='hapus': assert G<=A
            if mode=='parsial': assert not any((j,i) in G for i,j in G)
            continue
        m=lambda i,j: st[i,j] if (i,j) in st else 2*d[i,j]<Q
        for i,j,k in itertools.permutations(V,3):
            if m(i,j) and m(j,k) and (st.get((i,j)) or st.get((j,k))): assert st.get((i,k)) is True,'invarian'
        tb=tl=0
        for p in V:
            b={}
            def put(e,v):
                assert st.get(e,v)==v and b.get(e,v)==v,'bentrok'
                if e not in st: b[e]=v
            for x in V:
                if x!=p: put((p,x),m(p,x)); put((x,p),m(x,p))
            for x,y in itertools.permutations([v for v in V if v!=p],2):
                if m(x,p) and m(p,y): put((x,y),True)
                if (m(p,x) and not m(p,y)) or (m(y,p) and not m(x,p)): put((x,y),False)
            tb+=sum(v!=(e in A) for e,v in b.items()); tl+=sum(d[e] if e in A else Q-d[e] for e in b)
            tumpuk.append((tuple(v for v in V if v!=p),tuple(sorted({**st,**b}.items()))))
        assert tb*Q<=rho*tl,('rasio',tb,tl)
        if tl: maks=max(maks,F(tb*Q,tl))
    return maks
if __name__=='__main__':
    rnd=random.Random(2912)
    for mode,rho in(('hapus',2),('sunting',4),('parsial',4)):
        for n,N in((3,6000),(4,2500),(5,150)):
            c=0;mx=F(0)
            while c<N:
                d=layak(n,mode,rnd)
                if d is None: continue
                P=list(d)
                if mode=='hapus': A={e for e in P if d[e]<Q or rnd.random()<.5}
                else: A={e for e in P if rnd.random()<(.8 if 2*d[e]<Q+1 else .3)}
                mx=max(mx,jalan(n,d,A,rho,mode)); c+=1
            print(mode,f'n={n} titik LP={N} rasio terbesar per keadaan={float(mx):.4f} (batas {rho})',flush=True)
