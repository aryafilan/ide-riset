"""L-009. Sebaran jumlah lingkungan s(G)=min_f (max w-min w), w(v)=sum_{u~v} f(u), f bijeksi ke 1..n.
1) nilai eksak (semua permutasi) pada semua graf teratur terhubung kecil + beberapa gabungan lepas, dibandingkan batas spektral;
2) pencarian lokal pada graf insidensi bidang proyektif (batas bawah) dan graf teratur acak (perilaku khas)."""
import itertools,math,random,sys
import numpy as np, networkx as nx
random.seed(9); np.random.seed(9)
from uji_spektral_fungsi import sigma
def batas(A): n=len(A); return sigma(A)*math.sqrt((n*n-1)/3)
def eksak(A):
    n=len(A); N=[np.flatnonzero(A[v]) for v in range(n)]
    P=np.array(list(itertools.permutations(range(1,n+1))),dtype=np.int16)
    W=np.stack([P[:,N[v]].sum(1) for v in range(n)],1); return int((W.max(1)-W.min(1)).min())
def lokal(A,langkah=200000,ulang=3):
    n=len(A); best=10**9
    for _ in range(ulang):
        f=np.random.permutation(n)+1; w=A@f; m=w.mean(); g=lambda w:(np.abs(w-m)**8).sum()**(1/8)
        c=g(w); T=c/20
        for t in range(langkah):
            i,j=random.randrange(n),random.randrange(n)
            if i==j: continue
            w2=w+(f[j]-f[i])*(A[:,i]-A[:,j]); c2=g(w2)
            if c2<=c or random.random()<math.exp((c-c2)/T): f[i],f[j]=f[j],f[i]; w=w2;c=c2; best=min(best,int(w.max()-w.min()))
            T*=(1e-3)**(1/langkah)
    return best
print("eksak: graf, n, r, s, batas spektral")
from networkx.generators.atlas import graph_atlas_g
L=[G for G in graph_atlas_g() if len(G)>=3 and len({d for _,d in G.degree()})==1 and G.size()]
L+=[nx.cubical_graph(),nx.disjoint_union(nx.complete_graph(4),nx.complete_graph(4)),nx.circulant_graph(8,[1,4]),nx.circulant_graph(8,[1,2]),nx.complete_bipartite_graph(4,4),nx.complement(nx.cubical_graph())]
bad=0
for G in L:
    A=nx.to_numpy_array(G,dtype=int); s=eksak(A); b=batas(A); bad+= s<b-1e-9
    print(len(A),A[0].sum(),s,round(b,3))
print("graf:",len(L),"pelanggaran:",bad)
print("bidang proyektif orde q, k salinan: n, r, batas, pencarian lokal, lokal/(n sqrt r)")
D={2:[0,1,3],3:[0,1,3,9],5:[0,1,3,8,12,18]}
for q,S in D.items():
    m=q*q+q+1
    for k in (1,2):
        A=np.zeros((2*m*k,2*m*k),int)
        for c in range(k):
            for i in range(m):
                for d in S: A[2*m*c+i,2*m*c+m+(i+d)%m]=A[2*m*c+m+(i+d)%m,2*m*c+i]=1
        n=len(A); s=lokal(A,60000,2); print(q,k,n,q+1,round(batas(A),1),s,round(s/n/math.sqrt(q+1),3))
print("graf teratur acak: n, r, batas, pencarian lokal, lokal/(n sqrt r)")
for r in (3,4,6):
    for n in (16,32,64):
        A=nx.to_numpy_array(nx.random_regular_graph(r,n,seed=n+r),dtype=int); s=lokal(A,150000,2)
        print(n,r,round(batas(A),2),s,round(s/n/math.sqrt(r),3))
