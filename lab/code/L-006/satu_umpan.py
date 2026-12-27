"""L-006 Teorema 1': satu umpan yang terdominasi sudah cukup, untuk jarak L_q berbobot, q>=1.
Cek (a) syarat perlu pada rentang acak, (b) konstruksi satu umpan secara eksak (q bulat), (c) contoh alternatif yang tak dapat dimenangkan.
Jalankan: python3 satu_umpan.py [benih]"""
import sys, numpy as np
from fractions import Fraction as Q
from scipy.optimize import linprog
def lp(X,p,q):
    """margin terbesar t: sum a_j (z_ij - z_pj) >= t, a>=0, sum a = 1, z=(M-x)^q"""
    Z=(X.max(0)-X)**q; A=[np.r_[Z[p]-Z[i],1] for i in range(len(X)) if i!=p]; n=X.shape[1]
    r=linprog(np.r_[np.zeros(n),-1],A_ub=A,b_ub=np.zeros(len(A)),A_eq=[np.r_[np.ones(n),0]],b_eq=[1],bounds=[(0,None)]*n+[(None,None)])
    return -r.fun,r.x[:n]
def pangkat(X,w,q,T,a):
    """eksak: u=M, l=M-T*w/a^(1/q); satu umpan = l. Kembalikan nisbah N/M' (None = tak hingga)."""
    Xq=[[Q(float(x)) for x in r] for r in X]; n=len(w); M=[max(r[j] for r in Xq) for j in range(n)]; m=[min(r[j] for r in Xq) for j in range(n)]
    L=[Q(float(T*w[j]/a[j]**(1/q))) for j in range(n)]; l=[M[j]-L[j] for j in range(n)]
    assert all(l[j]<=m[j] for j in range(n)); W=[Q(float(x))**q for x in w]; out=[]
    for r in Xq+[l]:
        N=sum(W[j]*((r[j]-l[j])/L[j])**q for j in range(n)); D=sum(W[j]*((M[j]-r[j])/L[j])**q for j in range(n))
        out.append(None if D==0 else N/D)
    return out
def sertifikat(X,p,w,l,u,q):
    """alfa dari bukti (turunan F_c terhadap z di z_p), lalu diperiksa eksak. Kriteria dengan z_p=0 diberi alfa besar."""
    M=X.max(0); t=M-X[p]; nol=t==0; r=np.where(nol,1,t); N=((w*(X[p]-l)/(u-l))**q).sum(); D=((w*(u-X[p])/(u-l))**q).sum()
    g=(w/(u-l))**q*(((X[p]-l)/r)**(q-1)+N/D*((u-X[p])/r)**(q-1)); g=[Q(0) if k else Q(float(x)) for x,k in zip(g,nol)]
    Z=[[(Q(float(M[j]))-Q(float(x)))**q for j,x in enumerate(r)] for r in X]; m,n=X.shape; C=Q(0)
    for i in range(m):
        if i==p: continue
        sisa=sum(g[j]*(Z[i][j]-Z[p][j]) for j in range(n)); b=sum(Z[i][j] for j in range(n) if nol[j])
        if sisa<=0:
            if b==0: return False
            C=max(C,(1-sisa)/b)
    g=[C if k else x for x,k in zip(g,nol)]
    return all(sum(g[j]*(Z[i][j]-Z[p][j]) for j in range(n))>0 for i in range(m) if i!=p)
if __name__=="__main__":
    rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 1)
    for q in (1,1.5,2,3):
        ya=tidak=acak=langgar=gagal=tipis=0
        for it in range(100):
            m,n=rng.integers(4,9),rng.integers(2,5); X=rng.random((m,n))
            if it%2: X/=(X**rng.choice([.5,1,2])).sum(1,keepdims=True)
            w=rng.uniform(.2,1,n); mar=[lp(X,p,q) for p in range(m)]; ok={p for p in range(m) if mar[p][0]>1e-9}
            ya+=len(ok); tidak+=m-len(ok)
            if q==int(q):
                for p in ok:
                    t,a=mar[p]
                    if t<1e-6: continue
                    a=a+1e-3*t; v=pangkat(X,w,int(q),1e9,a); k=[float('inf') if x is None else x for x in v]
                    if not all(k[p]>k[i] for i in range(m+1) if i!=p) or min(range(m+1),key=lambda i:k[i])!=m: gagal+=1
            lo,hi=X.min(0),X.max(0)
            for _ in range(1000):
                z=np.exp(rng.uniform(-4,4,(2,n)))*(rng.random((2,n))<.7); e=np.exp(rng.uniform(-3,3,2)); l=lo-e[0]*z[0]; u=hi+e[1]*z[1]
                N=((w*(X-l)/(u-l))**q).sum(1); D=((w*(u-X)/(u-l))**q).sum(1); s=np.sort(N/(N+D)); acak+=1
                if s[-1]-s[-2]>1e-9 and int((N/(N+D)).argmax()) not in ok:
                    if q==int(q) and sertifikat(X,int((N/(N+D)).argmax()),w,l,u,int(q)): tipis+=1   # LP hanya kalah oleh toleransi
                    else: langgar+=1
        print(f"q={q}: lolos LP {ya}, tidak {tidak}; konstruksi satu umpan gagal {gagal}; rentang acak {acak}, pelanggaran syarat perlu {langgar}, margin LP di bawah toleransi tetapi bersertifikat eksak {tipis}",flush=True)
