"""L-005: revisi paling sedikit agar perbandingan lengkap a_ij konsisten dalam toleransi 1.
Pasangan (i,j), i<j, terpenuhi pada toleransi t bila |a_ij-(w_j-w_i)| <= t.
Mode: rasio (algoritma vs optimum eksak), gadget (reduksi dari penghapusan titik), jendela (batas panjang lintasan).
"""
import sys, random, itertools
import numpy as np
from scipy.optimize import milp, linprog, LinearConstraint, Bounds
from scipy.sparse import lil_matrix, csr_matrix
E=1e-6

def langgar(a,w,t):
    n=len(w); return sum(abs(a[i][j]-(w[j]-w[i]))>t+E for i in range(n) for j in range(i+1,n))

def eksak(a, batas=None, tl=120):
    """Program bulat big-M; M sah karena ada optimum dengan rentang w <= n*(maks|a|+1)."""
    n=len(a); P=[(i,j) for i in range(n) for j in range(i+1,n)]
    mx=max(abs(a[i][j]) for i,j in P); R=batas if batas else (n-1)*(mx+1); M=R+mx
    A=lil_matrix((2*len(P),n+len(P))); ub=[]
    for r,(i,j) in enumerate(P):
        for s,z in ((2*r,1),(2*r+1,-1)):
            A[s,j]=z; A[s,i]=-z; A[s,n+r]=-M; ub.append(1+z*a[i][j])
    lo=np.r_[[-R]*n,[0]*len(P)]; hi=np.r_[[R]*n,[1]*len(P)]; lo[0]=hi[0]=0
    s=milp(np.r_[[0]*n,[1]*len(P)],constraints=LinearConstraint(csr_matrix(A),-np.inf,ub),
           integrality=np.r_[[0]*n,[1]*len(P)],bounds=Bounds(lo,hi),options=dict(time_limit=tl))
    return round(s.fun), s.x[:n], s.status==0

def poros(a):
    n=len(a); return [np.array([a[i][j] for j in range(n)]) for i in range(n)]

def lp_poros(a,i):
    """Minimumkan jumlah kelebihan di atas 1, w dalam jendela poros i, pasangan mustahil (D>3) dibuang."""
    n=len(a); P=[(j,k) for j in range(n) for k in range(j+1,n) if i not in(j,k) and abs(a[j][k]-(a[i][k]-a[i][j]))<=3+E]
    if not P: return np.array(a[i],float),0.
    A=lil_matrix((2*len(P),n+len(P))); b=[]
    for r,(j,k) in enumerate(P):
        for s,z in ((2*r,1),(2*r+1,-1)):
            A[s,k]=z; A[s,j]=-z; A[s,n+r]=-1; b.append(1+z*a[j][k])
    bd=[(a[i][j]-1,a[i][j]+1) if j!=i else (0,0) for j in range(n)]+[(0,None)]*len(P)
    s=linprog(np.r_[[0]*n,[1]*len(P)],A_ub=csr_matrix(A),b_ub=b,bounds=bd,method='highs')
    return s.x[:n],s.fun

def matriks(n,f):
    a=[[0.]*n for _ in range(n)]
    for i in range(n):
        for j in range(i+1,n): a[i][j]=f(i,j); a[j][i]=-a[i][j]
    return a

def rasio(rng):
    D=[2,1,.5,.25,.1]
    mx={('lp',d):0 for d in D}; mx.update({('poros',d):0 for d in D}); cek=0
    for t in range(240):
        n=rng.randint(5,8); jenis=t%4
        if jenis==0: # solusi tersembunyi + galat + pencilan
            w=[rng.uniform(-3,3) for _ in range(n)]
            a=matriks(n,lambda i,j:w[j]-w[i]+(rng.uniform(-6,6) if rng.random()<.2 else rng.uniform(-1,1)))
        elif jenis==1: a=matriks(n,lambda i,j:rng.choice([-1.5,-1.2,-1,-.5,0,.5,1,1.2,1.5]))
        elif jenis==2: # galat di batas toleransi
            w=[rng.uniform(-1,1) for _ in range(n)]
            a=matriks(n,lambda i,j:w[j]-w[i]+rng.choice([-1,1,1.15,-1.15]))
        else: a=matriks(n,lambda i,j:rng.choice([1.05,1.2,-1.05,-1.2,0]))
        o,w,ok=eksak(a); assert ok
        assert langgar(a,w,1+1e-5)<=o
        L=[lp_poros(a,i) for i in range(n)]; Q=poros(a)
        # langkah bukti: ada poros dengan (dibuang)+(LP/4) <= 3 OPT
        def buang(i): return sum(abs(a[j][k]-(a[i][k]-a[i][j]))>3+E for j in range(n) for k in range(j+1,n) if i not in (j,k))
        assert min(buang(i)+L[i][1]/4 for i in range(n))<=3*o+1e-4; cek+=1
        for d in D:
            z=min(langgar(a,x,1+d) for x,_ in L); p=min(langgar(a,x,1+d) for x in Q)
            assert z<=12/d*o+1e-6 or d>4
            if d==2: assert p<=3*o
            if o: mx['lp',d]=max(mx['lp',d],z/o); mx['poros',d]=max(mx['poros',d],p/o)
            else: assert z==0
    print(cek,'instance; nisbah terbesar terhadap OPT(1):')
    for k,v in mx.items(): print('  %s delta=%s: %.2f'%(k[0],k[1],v))

def gadget(nv,busur,k,H,M):
    """Unsur: v_in, v_out, M unsur antara per busur, H poros A dan H poros B. theta=1/(k-1)."""
    th=1/(k-1); nama=[('in',v) for v in range(nv)]+[('out',v) for v in range(nv)]
    nama+=[('p',e,m) for e in range(len(busur)) for m in range(M)]+[('A',h) for h in range(H)]+[('B',h) for h in range(H)]
    ix={x:i for i,x in enumerate(nama)}; n=len(nama); a=[[0.]*n for _ in range(n)]
    def beri(x,y,c): a[ix[x]][ix[y]]=c; a[ix[y]][ix[x]]=-c
    for x in nama:
        if x[0] in 'AB': continue
        for h in range(H): beri(('A',h),x,.5); beri(('B',h),x,-.5)
    for g in range(H):
        for h in range(H): beri(('A',g),('B',h),-1)
    for v in range(nv): beri(('in',v),('out',v),1+th)
    for e,(u,v) in enumerate(busur):
        for m in range(M): beri(('out',u),('p',e,m),1); beri(('p',e,m),('in',v),1)
    return a

def hapus_titik(nv,busur,k):
    for r in range(nv+1):
        for X in itertools.combinations(range(nv),r):
            S=[v for v in range(nv) if v not in X]; h={v:1 for v in S}
            for _ in range(nv+1):
                for u,v in busur:
                    if u in h and v in h: h[v]=max(h[v],h[u]+1)
            if max(h.values(),default=0)<k: return r

def uji_gadget(rng):
    for nv,k,p in [(3,2,1),(3,3,1),(4,2,.6),(4,3,.8),(4,3,1),(4,2,1),(4,4,1)]:
        for _ in range(1 if p==1 else 2):
            B=[(u,v) for u in range(nv) for v in range(nv) if u!=v and (u<v if p==1 else True) and rng.random()<p*(1 if p==1 else .5)]
            r=hapus_titik(nv,B,k); a=gadget(nv,B,k,r+1,r+1); o,_,ok=eksak(a,batas=6,tl=200)
            print('titik',nv,'k',k,'busur',B,'unsur',len(a),'hapus',r,'revisi',o,'optimal' if ok else 'BATAS WAKTU')
            assert not ok or o==r

def jendela():
    """delta terkecil supaya lintasan P titik layak tanpa pelanggaran; harus memenuhi P(theta-3d)<=1+d."""
    for k in (2,3,4,6):
        for P in (k,k+1,2*k,5*k):
            a=gadget(P,[(i,i+1) for i in range(P-1)],k,1,1); n=len(a); A=[];b=[]
            for i in range(n):
                for j in range(i+1,n):
                    for z in (1,-1):
                        r=[0]*(n+1); r[j]=z; r[i]=-z; r[n]=-1; A.append(r); b.append(1+z*a[i][j])
            s=linprog([0]*n+[1],A_ub=np.array(A),b_ub=b,bounds=[(None,None)]*n+[(0,None)],method='highs')
            t=1/(k-1); bw=max(0,(P*t-1)/(3*P+1)); print('k',k,'P',P,'delta minimum %.5f, batas bukti %.5f'%(s.fun,bw)); assert s.fun>=bw-1e-7

if __name__=='__main__':
    rng=random.Random(5); m=sys.argv[1:] or ['rasio','gadget','jendela']
    if 'rasio' in m: rasio(rng)
    if 'jendela' in m: jendela()
    if 'gadget' in m: uji_gadget(rng)
