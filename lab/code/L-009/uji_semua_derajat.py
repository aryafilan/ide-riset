"""Teorema 10 (semua derajat besar) dan Teorema 11 (konstanta untuk label 1..n)."""
import numpy as np, math, random
rng=np.random.default_rng(7); random.seed(7)
def prima(m): return m>1 and all(m%d for d in range(2,int(m**.5)+1))
def matriks_N(l):
    """Sirkulan q x q berjumlah baris l: residu kuadratik + S dipilih serakah (potensial)."""
    q=2*l+1
    while not prima(q): q-=1
    D={x*x%q for x in range(1,q)}; t=l-len(D)
    a=np.arange(1,q); E=np.exp(2j*np.pi*np.outer(np.arange(q),a)/q)
    X=np.zeros(q-1,complex); S=[]
    lam=math.sqrt(2*math.log(4*q)/t) if t else 0
    pool=[s for s in range(q) if s not in D]
    for _ in range(t):
        Y=X+E[pool]; P=sum(np.exp(lam*(w*Y).real).sum(1) for w in (1,-1,1j,-1j))
        s=pool[int(P.argmin())]; S.append(s); pool.remove(s); X=X+E[s]
    c=np.zeros(q,int); c[list(D)+S]=1
    f=np.fft.fft(c); return q,t,c,abs(f[1:]).min(),abs(X).max()
def N_mat(c): q=len(c); return np.array([[c[(j-i)%q] for j in range(q)] for i in range(q)])
print("== N untuk setiap l ==")
R=[]
for l in range(3,601):
    q,t,c,sg,x=matriks_N(l); assert c.sum()==l; R.append((sg/math.sqrt(l),l,q,t))
print("min sigma/sqrt(l):",[tuple(round(v,3) for v in z) for z in sorted(R)[:4]],"median",round(np.median([z[0] for z in R]),3),"t maks",max(z[3] for z in R))
print("min untuk l>=100:",tuple(round(v,3) for v in min(z for z in R if z[1]>=100)))

def cocok_sempurna(ad):
    """Pencocokan sempurna acak pada matriks boolean ad (Kuhn)."""
    n=len(ad); mr=[-1]*n
    nb=[list(rng.permutation(np.flatnonzero(ad[i]))) for i in range(n)]
    def go(i,vis):
        for j in nb[i]:
            if mr[j]<0: mr[j]=i; return True
        for j in nb[i]:
            if j not in vis:
                vis.add(j)
                if go(mr[j],vis): mr[j]=i; return True
        return False
    for i in range(n):
        if not go(i,set()): return None
    r=[0]*n
    for j,i in enumerate(mr): r[i]=j
    return r
def reduksi(T,l,t,n0):
    """Kelas partisi terbelah acak dengan pasangan u,u' berlawanan; kolom 2p,2p+1 berpasangan."""
    q,_,c,sg,_=matriks_N(l); N=N_mat(c); h=n0//2
    x=np.empty(n0,int); x[0::2]=rng.choice([-1,1],h); x[1::2]=-x[0::2]
    pos=np.flatnonzero(x>0); neg=np.flatnonzero(x<0); g=n0//T
    rows=[];y=[]
    for j in range(T):
        a=rng.permutation(pos).reshape(g,T//2); b=rng.permutation(neg).reshape(g,T//2)
        sets=np.zeros((g,n0),int)
        for i in range(g): sets[i,a[i]]=1; sets[i,b[i]]=1
        for k in range(0,g,q): rows.append(N@sets[k:k+q])
        y+= [(-1)**j]*g
    M=np.vstack(rows); y=np.array(y)
    # pasangan baris: (kelas 2i, indeks) dengan (kelas 2i+1, indeks)
    Q=[(2*i*g+k,(2*i+1)*g+k) for i in range(T//2) for k in range(g)]
    A=M.copy()
    for _ in range(t//2):
        ok=np.array([[not A[np.ix_(z,(2*p,2*p+1))].any() for p in range(h)] for z in Q])
        m=cocok_sempurna(ok); assert m is not None
        for z,p in zip(Q,m): A[np.ix_(z,(2*p,2*p+1))]=1
    if t%2:
        m=cocok_sempurna(A==0); assert m is not None
        A[np.arange(n0),m]+=1
    return A,M,x,y,sg,N
print("== Reduksi untuk r=Tl+t ==")
cnt=0;viol=0;cek=0
for T,l in ((4,3),(4,5),(8,3),(8,4)):
    q=matriks_N(l)[0]
    for t in range(T):
        r=T*l+t; n0=T*q
        while n0<8*r+2*t: n0+=T*q
        A,M,x,y,sg,N=reduksi(T,l,t,n0)
        assert A.max()==1 and (A.sum(0)==r).all() and (A.sum(1)==r).all()
        w=np.concatenate([A@x,A.T@y]); assert x.sum()==0==y.sum()
        assert np.ptp(w)==(2 if r%2 else 0),(r,np.ptp(w))
        sm=min(sg,l)
        for _ in range(60):
            z=x.copy(); i=rng.integers(0,n0,rng.integers(1,n0)); z[i]=rng.choice([-1,1],len(i))
            e1=((M@z)**2).sum()
            # jumlah kuadrat himpunan: N invertibel
            G=0; g=n0//T
            for k in range(0,n0,q): G+=(np.linalg.solve(N,(M@z)[k:k+q])**2).sum()
            cek+=1; viol+= e1<sm**2*G-1e-6 or abs(A@z).max()<abs(M@z).max()-t
        cnt+=1
print("instans",cnt,"pewarnaan",cek,"pelanggaran",viol)

print("== Belahan tepat untuk label 1..n ==")
def tanda(V,it=40):
    """Penyeimbang heuristik: tanda acak lalu perbaikan lokal pada jumlah pangkat 4."""
    m=V.shape[1]; e=rng.choice([-1,1],m); s=V@e
    for _ in range(it):
        ch=False
        for j in rng.permutation(m):
            s2=s-2*e[j]*V[:,j]
            if (s2.astype(float)**4).sum()<(s.astype(float)**4).sum(): s=s2;e[j]=-e[j];ch=True
        if not ch: break
    return e
def belah(A):
    n=len(A); kelas=[(list(rng.permutation(n)),1,n)]; f=np.zeros(n); geser=[]; koef=0
    while kelas:
        P=[];nx=[];d=None
        for C,lo,hi in kelas:
            m=len(C); assert m==hi-lo+1
            if m%2: f[C.pop()]=(lo+hi)/2
            if m>1: P+= [(C[2*i],C[2*i+1],k) for i in range(m//2) for k in [len(nx)//2]]; nx+=[[[],lo,lo+m//2-1],[[],hi-m//2+1,hi]]; d=(nx[-1][1]-nx[-2][1])/2
        if not P: break
        V=np.array([A[:,u]-A[:,v] for u,v,_ in P]).T
        assert (V**2).sum(0).max()<=2*A.sum(0).max()
        e=tanda(V); geser.append(abs(V@e).max()*d); koef+=d
        for (u,v,k),s in zip(P,e):
            if s<0:u,v=v,u
            nx[2*k+1][0].append(u); nx[2*k][0].append(v)
        kelas=[tuple(z) for z in nx]
    return f,koef,geser
import networkx as nx_
for n,r in ((64,4),(97,6),(200,9),(333,16),(511,8),(512,20)):
    if n*r%2: n+=1
    A=nx_.to_numpy_array(nx_.random_regular_graph(r,n,seed=1)).astype(int)
    f,k,g=belah(A); assert sorted(f)==list(range(1,n+1))
    w=A@f; assert abs(w-r*(n+1)/2).max()<=sum(g)+1e-6
    print(n,r,"sebaran/(n sqrt r)=%.3f"%(np.ptp(w)/n/math.sqrt(r)),"koef/n=%.4f"%(k/n),"batas (n+log2 n+1)/2n=%.4f"%((n+math.log2(n)+1)/2/n))
for n in range(1,20000):
    m=n;k=0
    while m>1: k+=((m+1)//2)/2; m//=2
    assert k<=(n+math.log2(n)+1)/2+1e-9
print("jumlah koefisien <= (n+log2 n+1)/2 untuk n<20000")
