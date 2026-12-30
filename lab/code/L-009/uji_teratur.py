"""Uji Teorema 8 (L-009): reduksi 2-2 Set Splitting ke graf teratur berkekuatan +-1."""
import numpy as np, random, itertools
def singer(k):                      # komplemen desain Hadamard: h=2^k-1, bobot 2^(k-1), lambda 2^(k-2)
    h=2**k-1
    return np.array([[bin(i&j).count('1')%2 for j in range(1,h+1)] for i in range(1,h+1)])
def warnai(S):                      # kelas saling lepas, serakah
    kelas=[]
    for s in S:
        for c in kelas:
            if all(not set(s)&set(t) for t in c): c.append(s); break
        else: kelas.append([s])
    return kelas
def bangun(nX,S,k):
    """Kembalikan M (Th x Th), daftar himpunan-T per kelas, T, h, W, dan gawai per S."""
    K=warnai(S); c=len(K); T=4
    while c+T//4+1>T: T+=4
    g=T//4; nW=nX; gaw=[]; cls=[[] for _ in range(T)]
    for j,C in enumerate(K):
        for s in C:
            F=list(range(nW,nW+T-4)); nW+=T-4
            E=[list(range(nW+4*i,nW+4*i+4)) for i in range(g)]; nW+=T
            A=[list(s)+F]; cls[j].append(A[0])
            for i in range(g): A.append(F+E[i]); cls[c+i].append(A[-1])
            A.append(sum(E,[])); cls[c+g].append(A[-1]); gaw.append((s,F,E,A))
    q=2**k-1                         # ukuran kelompok; 2|W|/T harus kelipatan q
    while (2*nW)%(T*q): nW+=1
    h=2*nW//T
    for C in cls:                    # cermin lalu isi dengan himpunan boneka dari pasangan (u,u')
        C+= [[u+nW for u in s] for s in C]
        ter=set(u for s in C for u in s)
        sisa=[u for u in range(nW) if u not in ter]; assert len(sisa)%(T//2)==0
        for i in range(0,len(sisa),T//2):
            C.append([v for u in sisa[i:i+T//2] for v in (u,u+nW)])
        assert len(C)==h and sorted(u for s in C for u in s)==list(range(2*nW))
        random.shuffle(C)
    N=singer(k); M=[]
    for C in cls:
        I=np.zeros((h,2*nW),int)
        for i,s in enumerate(C): I[i,s]=1
        for a in range(0,h,q): M.append(N@I[a:a+q])
    return np.vstack(M),cls,T,h,nW,gaw
random.seed(1); np.random.seed(1); jml=0; minr=9
for uji in range(120):
    nX=random.choice([8,12,16]); x0=[1]*(nX//2)+[-1]*(nX//2); random.shuffle(x0)
    P=[i for i in range(nX) if x0[i]>0]; Q=[i for i in range(nX) if x0[i]<0]
    m=random.randint(2,nX//2); S=[random.sample(P,2)+random.sample(Q,2) for _ in range(m)]
    k=random.choice([2,3,4]); M,cls,T,h,nW,gaw=bangun(nX,S,k)
    n=2*nW; r=T*2**(k-1)
    assert M.shape==(n,n) and M.max()==1 and (M.sum(0)==r).all() and (M.sum(1)==r).all()
    # kelengkapan
    x=np.array([1,-1]*(nW//2+1))[:nW]; x[:nX]=x0
    for s,F,E,A in gaw:
        x[F]=[1,-1]*(len(F)//2)
        for e in E: x[e]=[1,-1,1,-1]
    x=np.concatenate([x,-x]); assert (M@x==0).all() and x.sum()==0
    y=np.concatenate([np.full(h,(-1)**j) for j in range(T)]); assert (M.T@y==0).all() and y.sum()==0
    # kesahihan: energi pada pewarnaan sembarang (acak dan dekat-seimbang)
    for t in range(40):
        z=np.random.choice([1,-1],n) if t%2 else x*np.where(np.random.rand(n)<random.choice([.02,.1,.3]),-1,1)
        V=sum(z[s].sum()!=0 for C in cls for s in C); w=M@z
        assert w@w>=2**k*V                       # (h0+1)V
        for s,F,E,A in gaw: assert z[list(s)].sum()==0 or any(z[a].sum()!=0 for a in A)
        if V: minr=min(minr,abs(w).max()/np.sqrt(2**k*V/n)); jml+=1
print('120 instans: M 0/1, r-teratur, lengkap, M^T y=0; energi dipenuhi pada',jml,'pewarnaan; rasio D/batas terkecil %.3f'%minr)
# gawai T=8 menyeluruh: S(4),F(4),E(8)
b=0
for z in itertools.product([1,-1],repeat=16):
    s,F,E1,E2=sum(z[:4]),sum(z[4:8]),sum(z[8:12]),sum(z[12:])
    if s+F==0 and F+E1==0 and F+E2==0 and E1+E2==0: assert s==0; b+=1
print('gawai T=8: 65536 pewarnaan, seimbang semua',b,', tak ada yang melanggar')
