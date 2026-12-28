"""Uji setiap ketaksamaan pada bukti Teorema 5 (L-007): perbaikan hierarki lalu PIVOT per blok.
Rantai 0..h dengan blok Lukasiewicz bertinggi eta_1..eta_m (e_0=0, e_s=e_{s-1}+eta_s=..., e_m=h).
x* relasi T-transitif simetris (tertanam), x = x* + galat, H = hierarki SEMBARANG (juga yang buruk)."""
import random, sys
from collections import Counter
from fractions import Fraction as F

def buat(eta):
    e=[0]
    for a in eta: e.append(e[-1]+a)
    h=e[-1]
    def blok(v): return sum(1 for t in e[1:] if v>=t)      # indeks 0..m; m = puncak
    def T(a,b):
        s=blok(min(a,b))
        if s==len(eta) or blok(max(a,b))!=s: return min(a,b)
        return max(e[s],a+b-e[s+1])
    return e,h,blok,T

def tutup(x,n,T):
    for l in range(n):
        for j in range(n):
            for k in range(n):
                if j!=k: x[j][k]=max(x[j][k],T(x[j][l],x[l][k]))
    return x
def transitif(x,n,T):
    return all(x[j][k]>=T(x[j][l],x[l][k]) for j in range(n) for k in range(n) for l in range(n))

def tanam(n,eta,e,h,blok,T,rng):
    # hierarki acak; di tiap tingkat, nilai antarkelas acak di dalam blok lalu ditutup
    m=len(eta); x=[[h]*n for _ in range(n)]
    def isi(P,s):
        if s==m or len(P)==1: return
        q=rng.choice([1,1,2,2,3,4]); lab={v:rng.randrange(q) for v in P}
        if rng.random()<.3: lab={v:(1 if rng.random()<.15 else 0) for v in P}
        d={}
        for a in set(lab.values()):
            for b in set(lab.values()):
                if a<b: d[a,b]=d[b,a]=rng.randrange(e[s],e[s+1])
        for j in P:
            for k in P:
                if lab[j]!=lab[k]: x[j][k]=d[lab[j],lab[k]]
        for a in set(lab.values()): isi([v for v in P if lab[v]==a],s+1)
    isi(list(range(n)),0)
    return tutup(x,n,T)

def hier_acak(z,n,m,rng,mode):
    # hierarki H: z diganggu (gabung/pindah titik), atau acak penuh
    lab=[[0]*n for _ in range(m+1)]   # lab[s][v], kelas tingkat s
    for s in range(1,m+1):
        ids={}
        for v in range(n):
            r=min(u for u in range(n) if u==v or z[u][v]>=s); lab[s][v]=r
    if mode==0: pass
    else:
        for s in range(1,m+1):
            for v in range(n):
                if rng.random()<(.1 if mode==1 else .5): lab[s][v]=lab[s][rng.randrange(n)]
            if mode==1 and rng.random()<.4:
                a,b=rng.randrange(n),rng.randrange(n); A,B=lab[s][a],lab[s][b]
                lab[s]=[A if t==B else t for t in lab[s]]
    out=[[m]*n for _ in range(n)]
    for j in range(n):
        for k in range(n):
            if j!=k:
                t=0
                while t<m and lab[t+1][j]==lab[t+1][k]: t+=1
                out[j][k]=t
    return out

def perbaiki(x,zH,n,m,c):
    """H'': titik yang barisnya menyimpang > c|A| dari baris terbanyak dipisahkan mulai tingkat s."""
    pisah=[m+1]*n; U=[]; info=[]
    for s in range(1,m+1):
        sudah=set()
        for v in range(n):
            if v in sudah: continue
            A=[u for u in range(n) if u==v or zH[u][v]>=s]; sudah|=set(A)
            P=[u for u in range(n) if u==v or zH[u][v]>=s-1]
            E=[u for u in P if u not in set(A)]
            if not E: continue
            mA={k:Counter(x[j][k] for j in A).most_common(1)[0][0] for k in E}
            for j in A:
                ham=sum(x[j][k]!=mA[k] for k in E)
                info.append((s,j,len(A),ham))
                if ham>c*len(A) and pisah[j]>s: pisah[j]=s
    z=[[m if j==k else min(zH[j][k],pisah[j]-1,pisah[k]-1) for k in range(n)] for j in range(n)]
    split=0
    for s,j,a,ham in info:
        if pisah[j]==s: split+=a
        elif pisah[j]>s: U.append(ham)
    return z,split,sum(U)

def pivot_blok(x,z,n,eta,e,T,rng):
    """Nilai akhir: mayoritas antarkelas lalu PIVOT berbobot |A| pada setiap induk."""
    m=len(eta); y=[[x[j][j]]*n for j in range(n)]
    for s in range(m):
        sudah=set()
        for v in range(n):
            if v in sudah: continue
            P=[u for u in range(n) if u==v or z[u][v]>=s]; sudah|=set(P)
            K={}
            for u in P: K.setdefault(min(w for w in P if w==u or z[u][w]>=s+1),[]).append(u)
            R=list(K); d={}
            for a in R:
                for b in R:
                    if a<b:
                        cc=Counter(x[j][k] for j in K[a] for k in K[b] if e[s]<=x[j][k]<e[s+1])
                        d[a,b]=d[b,a]=cc.most_common(1)[0][0] if cc else e[s]
            sisa=R[:]
            while sisa:
                i=rng.choices(sisa,[len(K[a]) for a in sisa])[0]; sisa.remove(i)
                for a in sisa:
                    for b in sisa:
                        if a<b:
                            p,q=d[i,a],d[i,b]; lo=T(p,q)
                            # residu di dalam blok: jarak 1..eta
                            hi=e[s+1]-max(1,abs(p-q)); nv=max(lo,min(hi,d[a,b])); d[a,b]=d[b,a]=nv
            for a in R:
                for b in R:
                    if a!=b:
                        for j in K[a]:
                            for k in K[b]: y[j][k]=d[a,b]
    return y

def uji(n,eta,p,mode,c,rng):
    e,h,blok,T=buat(eta); m=len(eta)
    xs=tanam(n,eta,e,h,blok,T,rng); assert transitif(xs,n,T)
    x=[r[:] for r in xs]
    if rng.random()<.5:
        for j in range(n):
            for k in range(j):
                if rng.random()<p: x[j][k]=x[k][j]=rng.randrange(h+1)
    else:   # galat terpusat pada beberapa titik
        for j in rng.sample(range(n),max(1,int(p*n))):
            for k in range(n):
                if j!=k and rng.random()<.6: x[j][k]=x[k][j]=rng.randrange(h+1)
    zs=[[blok(xs[j][k]) for k in range(n)] for j in range(n)]
    zH=hier_acak(zs,n,m,rng,mode)
    pr=[(j,k) for j in range(n) for k in range(j)]
    err=sum(x[j][k]!=xs[j][k] for j,k in pr); dis=sum(zH[j][k]!=zs[j][k] for j,k in pr)
    idx=sum(zH[j][k]!=blok(x[j][k]) for j,k in pr)
    z,split,U=perbaiki(x,zH,n,m,c)
    S=sum(z[j][k]!=zH[j][k] for j,k in pr)
    b1=6*dis+(14*err+2*dis)/c; b2=(8+6*c)*dis+14*err
    assert S<=split<=b1,(S,split,b1); assert U<=b2,(U,b2)
    # wakil acak: harapan biaya eksak; dan pemeriksaan bahwa satu pilihan wakil menghasilkan relasi T-transitif
    harap=F(0)
    kelas={}
    for v in range(n):
        for s in range(m+1): kelas[v,s]=[u for u in range(n) if u==v or z[u][v]>=s]
    def jepit(v,s): return max(e[s],min(e[s+1]-1,v))
    for j,k in pr:
        s=z[j][k]
        if s==m: harap+=x[j][k]!=h; continue
        A,B=kelas[j,s+1],kelas[k,s+1]
        harap+=F(sum(jepit(xs[a][b],s)!=x[j][k] for a in A for b in B),len(A)*len(B))
    batas=idx+S+2*U+err
    assert harap<=batas,(harap,batas)
    w={}
    for v in range(n):
        for s in range(m+1):
            t=(s,min(kelas[v,s]))
            if t not in w: w[t]=rng.choice(kelas[v,s])
    y=[[h if (j==k or z[j][k]==m) else jepit(xs[w[z[j][k]+1,min(kelas[j,z[j][k]+1])]][w[z[j][k]+1,min(kelas[k,z[j][k]+1])]],z[j][k]) for k in range(n)] for j in range(n)]
    assert transitif(y,n,T)
    q=pivot_blok(x,z,n,eta,e,T,rng); assert transitif(q,n,T)
    q0=pivot_blok(x,zH,n,eta,e,T,rng)
    bi=lambda y:sum(x[j][k]!=y[j][k] for j,k in pr)
    D=max(1,err+dis)
    return float(F(split)/b1) if b1 else 0, float(U/b2) if b2 else 0, float(harap/batas) if batas else 0, bi(q)/D, bi(q0)/D

def jebakan(N,eta=(3,1),c=F(3,5)):
    """Dua titik a,j yang harus terpisah; H menggabungnya. Tanpa perbaikan biayanya tumbuh ~N."""
    rng=random.Random(1); e,h,blok,T=buat(eta); m=len(eta); n=N+2
    x=[[h]*n for _ in range(n)]
    for k in range(2,n):
        x[0][k]=x[k][0]=2; x[1][k]=x[k][1]=1
        for l in range(2,n):
            if l!=k: x[k][l]=2
    x[0][1]=x[1][0]=2
    assert transitif(x,n,T)
    zH=[[blok(v) for v in r] for r in x]; zH[0][1]=zH[1][0]=1
    z,_,_=perbaiki(x,zH,n,m,c)
    b=lambda y:sum(x[j][k]!=y[j][k] for j in range(n) for k in range(j))
    return b(pivot_blok(x,zH,n,eta,e,T,rng)),b(pivot_blok(x,z,n,eta,e,T,rng))

if __name__=="__main__":
    rng=random.Random(20261228); tot=0
    print("eta | mode H | banyak | maks split/batas, U/batas, harapan/batas | maks biaya/(err+dis): dengan, tanpa perbaikan")
    for eta in [(2,1),(1,2),(3,1),(1,3),(2,2),(3,3),(2,1,3),(1,1,1,1),(3,1,3,1),(4,4,4)]:
        for mode in (0,1,2):
            M=[0]*5; N=int(sys.argv[1]) if len(sys.argv)>1 else 120
            for _ in range(N):
                r=uji(rng.choice([4,5,6,8,10,14,18]),eta,rng.choice([0,.02,.1,.3]),mode,rng.choice([F(1,10),F(3,10),F(3,5),F(1),F(2)]),rng)
                M=[max(a,b) for a,b in zip(M,r)]; tot+=1
            print(eta,mode,N,*("%.3f"%a for a in M),flush=True)
    print("total",tot,"tanpa pelanggaran")
    print("jebakan (biaya tanpa, dengan perbaikan):",{N:jebakan(N) for N in (5,10,20,40,80)})
