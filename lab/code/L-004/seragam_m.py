"""L-004, sesi 2026-12-25 23.32 WIB. Pakai: python3 seragam_m.py mandiri | seragam | profil
mandiri : uji Teorema 7 langsung dari definisi, kode terpisah dari batas_profil.py (massa, banyak kelas lahir, Lema)
seragam : Teorema 9, batas bawah (Teorema 7) dan skema terpotong dibanding T_m(N)=N/(1+m(N^{1/m}-1))
profil  : eksplorasi Q.5, skema (LP) dibanding batas Teorema 7 terbaik atas semua subbarisan taraf"""
import sys, itertools, random, math
from fractions import Fraction as F
from collections import Counter, defaultdict

def mandiri():
    rng=random.Random(20261225); tot=0
    for n,rep in [((2,3,3),800),((2,3,4),800),((3,3,4),500),((2,4,5),400),((3,5),500),((3,9,27),4),((3,6,7,8),6)]:
        m=len(n); V=list(itertools.product(*map(range,n))); M=len(V)
        assert all(sum(F(1,n[a]*n[b]) for a in range(j,m-1) for b in range(j,m-1) if a!=b)<=F(1,n[j]) for j in range(m-1))
        for _ in range(rep):
            lab=[() for _ in V]; X=[]; p_sebar=rng.random()
            for j in range(m):
                kel=defaultdict(list); order=list(range(M)); rng.shuffle(order)
                if rng.random()<.5:
                    i0=rng.randrange(j,m); order.sort(key=lambda v:(V[v][i0],rng.random()<p_sebar))
                baru=[None]*M; cnt=Counter()
                for v in order:
                    L=kel[lab[v]]
                    cand=[K for K in L if all(any(V[v][i]==V[u][i] for i in range(j,m)) for u in K[1])]
                    if cand: K=cand[0] if rng.random()<.8 else rng.choice(cand)
                    else: K=(cnt[lab[v]],[]); cnt[lab[v]]+=1; L.append(K)
                    K[1].append(v); baru[v]=lab[v]+(K[0],)
                lab=baru; X.append(list(lab))
            k=[len(set(x)) for x in X]; ut=[]
            for j in range(m):
                d=defaultdict(Counter)
                for v in range(M): d[X[j][v]][V[v][-1]]+=1
                u={y:max(c,key=lambda t:(c[t],-t)) for y,c in d.items()}; ut.append(u)
                if j<m-1:
                    for y,c in d.items():
                        for t,h in c.items(): assert t==u[y] or F(h,M)<=F(1,n[-1]*n[j]),("lema",n,j)
            b=[]
            for v in range(M):
                j=m
                while j>0 and ut[j-1][X[j-1][v]]==V[v][-1]: j-=1
                assert j<m; b.append(j)
            N=[len({X[j][v] for v in range(M) if b[v]==j}) for j in range(m)]
            for l in range(m): assert sum(N[:l+1])<=k[l],("banyak",n)
            assert n[-1]<=N[0]+sum(F(N[j],n[j-1]) for j in range(1,m))
            assert n[-1]<=k[0]+sum(F(k[j]-k[j-1],n[j-1]) for j in range(1,m)); tot+=1
    print("rantai acak:",tot,"tanpa pelanggaran (Lema, massa, banyak kelas lahir, Teorema 7)")

def T(N,m): return N/(1+m*math.expm1(math.log(N)/m))

def lp_skema(c,aktif):
    """harga skema dengan kelompok pada himpunan aktif (indeks 1..m), LP pecahan tanpa pembulatan s"""
    from scipy.optimize import linprog
    m=len(c); N=float(c[-1]); d=[1.0]+[float(x) for x in c]; A=[];B=[]
    for l in range(1,m+1):
        A.append([N*d[i-1]/d[l] if i<=l else 0. for i in aktif]+[-1.]); B.append(-sum(d[i-1]/d[l] for i in aktif if i>l))
    sc=max(1.,N**.5); A=[[x/sc for x in r[:-1]]+[-1.] for r in A]; B=[x/sc for x in B]
    r=linprog([0]*len(aktif)+[1],A_ub=A,b_ub=B,A_eq=[[1]*len(aktif)+[0]],b_eq=[1],method="highs")
    return r.fun*sc if r.status==0 else math.inf

def terpotong(c,eps):
    """skema bukti Teorema 9: s_i sebanding x_i-1, kelompok 1..q dengan c_{q-1}/c_1<=eps T"""
    m=len(c); N=float(c[-1]); t=eps*T(N,m); d=[1.]+[float(x) for x in c]
    q=max(i for i in range(1,m+1) if d[i-1]/d[1]<=max(1,t))
    w=[d[1]]+[d[i]/d[i-1]-1 for i in range(2,q+1)]; R=N/sum(w)
    return max(sum((R*w[i-1]+1)*d[i-1] for i in range(1,min(l,q)+1))/d[l]+sum(d[i-1] for i in range(l+1,q+1))/d[l] for l in range(1,m+1))

def seragam():
    rng=random.Random(5)
    print("e=log10 N, m | bawah/T | skema pada profil geometris/T | terburuk 300 profil acak /T  (eps terbaik dari daftar)")
    for e in (12,24,48,96):
        N=10**e
        for m in sorted({2,3,4,6,10,round(math.log(N)/2),round(math.log(N))}):
            a=N**(1/m); best=0
            for i0 in range(1,m+1):
                n=[math.ceil(a**i-1e-9*a**i) for i in range(i0,m)]+[N]
                if n[0]<2: continue
                s=0; ok=True
                for x in reversed(n[:-1]):
                    s+=1/x; ok&=s*s<=1/x   # cukup untuk (S)
                if m-i0<=1 or ok or (m-i0==2 and n[1]>=2): best=max(best,N/(n[0]+sum(n[i]/n[i-1]-1 for i in range(1,len(n)))))
            sk=lambda c:min(terpotong(c,x) for x in (.003,.01,.03,.1,.3,1))
            def acak():
                z=[rng.random()**rng.choice((.5,1,2,4)) for _ in range(m)]; s=sum(z); u=0; c=[]
                h=rng.random()
                for y in z: u+=h*y/s+(1-h)/m; c.append(max(1,round(N**min(u,1))))
                c[-1]=N; return c
            g=[max(1,round(a**i)) for i in range(1,m)]+[N]
            def grup(c):
                r=math.inf
                for dl in (0,.1,.3,.6,1):
                    top=[];i=0;f=1
                    while i<len(c):
                        k=i
                        while k+1<len(c) and c[k+1]<=(1+dl)*c[i]: k+=1
                        top.append(c[k]); f=max(f,c[k]/c[i]); i=k+1
                    r=min(r,f*sk(top))
                return r
            print(e,m,"| %.4f | %.4f | %.4f"%(best/T(N,m),grup(g)/T(N,m),max(grup(acak()) for _ in range(300))/T(N,m)),flush=True)

def profil():
    rng=random.Random(11); hasil=[]
    for m in (2,3,4,5):
        w=(0,)
        for _ in range(250 if m<5 else 120):
            e=rng.choice((6,9,12)); u=sorted(rng.random() for _ in range(m-1)); c=[max(2,round(10**(e*x))) for x in u]+[10**e]
            at=min(lp_skema(c,A) for r in range(1,m+1) for A in itertools.combinations(range(1,m+1),r))
            bw=1
            for r in range(1,m+1):
                for S in itertools.combinations(c,r):
                    if all(sum(1/(S[a]*S[b]) for a in range(j,r-1) for b in range(j,r-1) if a!=b)<=1/S[j] for j in range(r-1)):
                        bw=max(bw,S[-1]/(S[0]+sum(S[i]/S[i-1]-1 for i in range(1,r))))
            w=max(w,(at/bw,c,at,bw))
        print("m",m,"nisbah atas/bawah terbesar %.3f"%w[0],w[1:],flush=True)
{"mandiri":mandiri,"seragam":seragam,"profil":profil}[sys.argv[1]]()
