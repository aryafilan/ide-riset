"""L-004, Teorema 5 dan 6: pewarnaan tersarang lewat label bit.
Uji keabsahan dan batas pada keluarga graf tersarang acak."""
import random
from math import floor,log2
def warnai(n,adj,urut):
    """adj[l][v]: tetangga pada taraf l (tersarang). Kembalikan N_l, label."""
    m=len(adj); pos={v:i for i,v in enumerate(urut)}
    back=[[[u for u in adj[l][v] if pos[u]<pos[v]] for v in range(n)] for l in range(m)]
    d=[max(len(b) for b in back[l]) for l in range(m)]
    e=[floor(log2(x+1)) for x in d]; s=len(set(e))
    N=[]
    for l in range(m):
        q=1
        while q<s*2**(e[l]+1): q*=2
        N.append(q)
    lam={}
    for v in urut:
        blok=set()
        for l in range(m):
            for u in back[l][v]: blok.add((lam[u]%N[l],N[l]))
        c=next((c for c in range(N[-1]) if all(c%q!=r for r,q in blok)),None)
        assert c is not None
        lam[v]=c
    for l in range(m):
        for v in range(n):
            for u in adj[l][v]: assert lam[u]%N[l]!=lam[v]%N[l]
        assert N[l]<4*s*(d[l]+1)
    return d,N,s,[len({lam[v]%N[l] for v in range(n)}) for l in range(m)]
if __name__=="__main__":
    random.seed(1); worst=0
    for it in range(1500):
        n=random.randint(5,60); m=random.randint(1,7)
        if it%2:   # graf bobot acak
            w={(i,j):random.random()**random.choice([1,2,4]) for i in range(n) for j in range(i)}
        else:      # titik di bidang, ambang jarak
            P=[(random.random()**random.choice([1,3]),random.random()) for _ in range(n)]
            w={(i,j):((P[i][0]-P[j][0])**2+(P[i][1]-P[j][1])**2)**.5 for i in range(n) for j in range(i)}
        th=sorted(random.random() for _ in range(m))
        adj=[[[] for _ in range(n)] for _ in th]
        for (i,j),x in w.items():
            for l,t in enumerate(th):
                if x<t: adj[l][i].append(j); adj[l][j].append(i)
        o=list(range(n)); random.shuffle(o)
        d,N,s,k=warnai(n,adj,o); worst=max(worst,max(a/(b+1) for a,b in zip(k,d)))
    print("1500 keluarga, tanpa pelanggaran; rasio warna terpakai/(d+1) terbesar",worst)
    # graf kesamaan (relasi ekuivalensi fuzzy): label urutan DFS
    for it in range(3000):
        n=random.randint(2,60); m=random.randint(1,8)
        bl=[list(range(n))]
        lev=[]
        blocks=[[i] for i in range(n)]
        for l in range(m):
            nb=[];i=0
            while i<len(blocks):
                g=random.randint(1,3); nb.append(sum(blocks[i:i+g],[])); i+=g
            blocks=nb; D=max(map(len,blocks)); q=1
            while q<D:q*=2
            assert q<2*D
            for b in blocks: assert len({x%q for x in b})==len(b)
    print("3000 relasi ekuivalensi fuzzy acak: label DFS sah, rasio < 2")
