"""L-006 Teorema 1: umpan tanpa batas domain. LP konveks/konkaf vs TOPSIS min-maks sebenarnya.
Semua kriteria bertipe manfaat. Jalankan: python3 umpan_bebas.py [benih]"""
import sys, numpy as np; np.seterr(divide="ignore")
from scipy.optimize import linprog
def topsis(X,w,l,u):
    R=(X-l)/(u-l); N=((w*R)**2).sum(1); M=((w*(1-R))**2).sum(1)
    return N/(N+M), N, M
def lp(X,S,tanda):
    """F=sum a_j g_j+b_j x, a,b>=0; F(s)-t>=1, t-F(i)>=1. tanda=+1: (x-m)^2, -1: -(M-x)^2, 0: linear."""
    m,n=X.shape; lo=X.min(0); hi=X.max(0)
    G=(X-lo)**2 if tanda>0 else -(hi-X)**2 if tanda<0 else 0*X
    A=[]
    for i in range(m):
        s=-1 if i in S else 1
        A.append(np.r_[s*G[i],s*X[i],-s])
    r=linprog(np.r_[np.ones(2*n),0],A_ub=A,b_ub=-np.ones(m),bounds=[(0,None)]*(2*n)+[(None,None)])
    return (r.x[:n],r.x[n:2*n]) if r.status==0 else None
def umpan(X,w,ab,tanda,T=1e5):
    a,b=ab; a=a+1e-7*(1+b.max()); lo=X.min(0); hi=X.max(0)
    if tanda>0: l=lo-b/(2*a); u=l+T*(1+np.max((hi-l)/ (w/np.sqrt(a))))*w/np.sqrt(a)
    else: u=hi+b/(2*a); l=u-T*(1+np.max((u-lo)/(w/np.sqrt(a))))*w/np.sqrt(a)
    return l,u
def bobot(X,p):
    """dapatkah p menang dengan bobot saja (rentang asli)? pindai c, LP atas w_j^2"""
    lo=X.min(0);hi=X.max(0);R=(X-lo)/(hi-lo)
    for c in np.exp(np.linspace(-6,6,41)):
        F=R**2-c*(1-R)**2
        A=[F[i] for i in range(len(X)) if i!=p]
        r=linprog(np.zeros(X.shape[1]),A_ub=A,b_ub=-1e-6*np.ones(len(A)),A_eq=[F[p],np.ones(X.shape[1])],b_eq=[0,1],bounds=[(1e-6,None)]*X.shape[1])
        if r.status==0: return True
    return False
def nondom(X,p): return not any((X[i]>=X[p]).all() and (X[i]>X[p]).any() for i in range(len(X)) if i!=p)
if __name__=="__main__":
    rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 1)
    hit=dict(nd=0,lin=0,cek=0,cvx=0,gab=0,bobot=0,bobot_tanpa_lp=0); gagal=0; langgar=0; umpan_kalah=0; acak=0
    for it in range(150):
        m=rng.integers(4,9); n=rng.integers(2,5)
        X=rng.random((m,n)); 
        if it%2: # dekat bidang/bola supaya banyak yang tak terdominasi
            X=X/((X**rng.choice([.5,1,2])).sum(1,keepdims=True))
        w=rng.uniform(.2,1,n)
        ok=set()
        for p in range(m):
            if not nondom(X,p): continue
            hit['nd']+=1
            L=lp(X,{p},0); C=lp(X,{p},-1); V=lp(X,{p},1)
            hit['lin']+=L is not None; hit['cek']+=C is not None; hit['cvx']+=V is not None
            if C is not None or V is not None: ok.add(p)
            for ab,t in ((C,-1),(V,1)):
                if ab is None: continue
                l,u=umpan(X,w,ab,t); s,N,M=topsis(X,w,l,u)
                # urutan lewat N/M dalam presisi ganda; T besar -> pakai logit
                val=np.log(N)-np.log(M)
                if val.argmax()!=p: gagal+=1
                if t<0:
                    h=n//2; d1=np.r_[u[:h],l[h:]]; d2=np.r_[l[:h],u[h:]]
                    D=topsis(np.array([d1,d2]),w,l,u); vd=np.log(D[1])-np.log(D[2])
                    if vd.max()>=val.min(): umpan_kalah+=1
            b=bobot(X,p); hit['bobot']+=b; hit['bobot_tanpa_lp']+= b and p not in ok
        hit['gab']+=len(ok)
        lo=X.min(0);hi=X.max(0)
        for _ in range(2000):
            z=np.exp(rng.uniform(-4,4,(2,n)))*(rng.random((2,n))<.7); a=np.exp(rng.uniform(-3,3,2))
            s,_,_=topsis(X,w,lo-a[0]*z[0],hi+a[1]*z[1]); acak+=1
            q=int(s.argmax()); srt=np.sort(s)
            if srt[-1]-srt[-2]>1e-9 and q not in ok: langgar+=1
    print(hit,'konstruksi gagal',gagal,'umpan tidak kalah',umpan_kalah,'uji acak',acak,'pelanggaran syarat perlu',langgar)
