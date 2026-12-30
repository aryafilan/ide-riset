"""L-009. Uji Teorema 2 (blok berlangkah + Moser-Tardos), batas spektral untuk kekuatan sembarang, dan konstruksi Teorema 3."""
import math,random,itertools
import numpy as np, networkx as nx
from uji_spektral_fungsi import sigma
rng=np.random.default_rng(29)
def blok(A,a,maks=2000):
    """a terurut naik. Kembalikan penempatan dengan simpangan <= batas Teorema 2, banyak pengacakan ulang."""
    n=len(A); r=int(A.sum(1).max()); b=math.ceil(math.sqrt(r)); m=n//b; R=a[-1]-a[0]
    mu=a[:m*b].mean(); V=rng.permutation(n); B=[V[i*b:(i+1)*b] for i in range(m)]; f=np.empty(n); f[V[m*b:]]=a[m*b:]
    lab=[a[i:m*b:m] for i in range(m)]
    for L in lab: assert len(L)==b and abs(L.mean()-mu)<=R/b+1e-9
    for S,L in zip(B,lab): f[S]=rng.permutation(L)
    T=math.sqrt(r/2*math.log(2*math.e*(r*r*b+1)))*R; tot=r*R/b+(b-1)*R+T
    where=np.full(n,-1)
    for i,S in enumerate(B): where[S]=i
    ulang=0
    while True:
        w=A@f; bad=np.flatnonzero(abs(w-A.sum(1)*mu)>tot)
        if len(bad)==0: return w,tot,ulang
        ulang+=1; assert ulang<maks
        for i in set(where[np.flatnonzero(A[bad[0]])])-{-1}: f[B[i]]=rng.permutation(lab[i])
print("Teorema 2: n r | sebaran acak-blok, batas 2x simpangan, sebaran/(n sqrt r), pengacakan ulang, batas spektral")
for r,n in ((9,300),(16,600),(50,800),(100,1000),(300,1000)):
    A=nx.to_numpy_array(nx.random_regular_graph(r,n,seed=r)); w,t,u=blok(A,np.arange(1.,n+1)); s=w.max()-w.min()
    print(n,r,"|",int(s),int(2*t),round(s/n/math.sqrt(r),3),u,round(sigma(A)*math.sqrt((n*n-1)/3),1))
# batas spektral, kekuatan sembarang: s >= 2 sigma sd(a)
bad=c=0
for _ in range(60):
    n=random.choice((6,7,8)); r=random.choice([x for x in (2,3,4,5) if x<n and x*n%2==0])
    A=nx.to_numpy_array(nx.random_regular_graph(r,n,seed=random.randrange(10**6))); a=rng.integers(0,30,n).astype(float)
    P=np.array(list(itertools.permutations(a))); W=P@A; s=(W.max(1)-W.min(1)).min(); c+=1; bad+= s<2*sigma(A)*a.std()-1e-7
print("batas spektral kekuatan sembarang:",c,"kasus, pelanggaran",bad)
# Teorema 3: G_M dari M; sebaran terkecil atas kekuatan +-1 seimbang = 0 bila disc(M)=0, >= disc(M) bila tidak
ya=tidak=0
for _ in range(400):
    N=random.randint(2,4); k=random.randint(1,3); M=rng.integers(0,2,(k,N))
    disc=min(abs(M@np.array(x)).max() for x in itertools.product((1,-1),repeat=N))
    # satu salinan sudah memaksa: titik terasing berjumlah 0, baris menjumlah pewarnaan kolom
    xs=[np.array(x) for x in itertools.product((1,-1),repeat=N)]; zs=[np.array(z) for z in itertools.product((1,-1),repeat=k)]
    if disc==0:
        x=next(x for x in xs if abs(M@x).max()==0); H=np.block([[np.zeros((2*k,2*k)),np.vstack([M,M])],[np.vstack([M,M]).T,np.zeros((N,N))]])
        Z=np.zeros((2*k+N,2*k+N)); one=np.zeros((2,2)); G=np.block([[H,Z,np.zeros((2*k+N,2))],[Z,H,np.zeros((2*k+N,2))],[np.zeros((2,2*(2*k+N))),one]])
        z=np.ones(k); f=np.concatenate([z,-z,x,z,-z,-x,[1,-1]]); assert f.sum()==0 and abs(G@f).max()==0; ya+=1
    else:
        # semua pewarnaan kolom: maks |Mx| >= disc, dan titik terasing 0
        assert all(max(0,(M@x).max())-min(0,(M@x).min())>=disc for x in xs); tidak+=1
print("Teorema 3:",ya,"instance berdiskrepansi nol,",tidak,"lainnya, semua cocok")
