"""Teorema 8: u di kotak [l,h] tanpa syarat jumlah (u=w^2 untuk TOPSIS baku dengan kisaran bobot sebelum
normalisasi). Rusuk calon: satu koordinat r bebas, sisanya mengikuti tanda y.q_j dengan y.q_r=0.
Pembanding: seluruh n 2^(n-1) rusuk kotak, diuji di ambang kritis eta*."""
import numpy as np, itertools
rng=np.random.default_rng(11)
def emax(M,b,r,l,h):
    d=M[:,r]; b=b.copy(); b[r]=0; c=M@b
    A=d[0]*d[3]-d[2]*d[1]; B=c[0]*d[3]+d[0]*c[3]-c[2]*d[1]-d[2]*c[1]; C=c[0]*c[3]-c[2]*c[1]
    ts=[l[r],h[r]]
    if abs(A)>1e-15 and l[r]<-B/(2*A)<h[r]: ts.append(-B/(2*A))
    return max(A*t*t+B*t+C for t in ts)
def semua(M,l,h):
    n=len(l); return max(emax(M,np.insert(np.where(b,np.delete(h,r),np.delete(l,r)),r,0.),r,l,h)
        for r in range(n) for b in itertools.product((0,1),repeat=n-1))
def calon(M,l,h):
    n=len(l); best=-9; cnt=0
    for r in range(n):
        N=np.linalg.svd(M[:,r][None,:])[2][1:]; O=[j for j in range(n) if j!=r]; Q=(N@M[:,O]).T; S=set()
        for a,b in itertools.combinations(range(n-1),2):
            g=(Q@np.cross(Q[a],Q[b]))>0
            for z in (g,~g):
                for ea,eb in itertools.product((False,True),repeat=2):
                    w=z.copy(); w[a]=ea; w[b]=eb; S.add(tuple(w))
        for w in S:
            b=np.zeros(n); b[O]=np.where(w,h[O],l[O]); best=max(best,emax(M,b,r,l,h)); cnt+=1
    return best,cnt
def Ms(xk,xi,e):
    Dk=xk**2+(1-xk)**2; Di=xi**2+(1-xi)**2
    return np.array([xk**2-e*Dk,Dk,xi**2,Di])
for n,N in ((5,150),(6,100),(7,50),(8,20)):
    salah=0;cc=0
    for _ in range(N):
        xk,xi=rng.random((2,n)); w=rng.random((2,n)); l,h=w.min(0)**2,w.max(0)**2
        lo,hi=-1.,1.
        for _ in range(30):
            m=(lo+hi)/2
            if semua(Ms(xk,xi,m),l,h)>0: lo=m
            else: hi=m
        e=(lo+hi)/2; a,c1=calon(Ms(xk,xi,e-1e-6),l,h); b,_=calon(Ms(xk,xi,e+1e-6),l,h); salah+=(a<=0)+(b>0); cc+=c1
    print(f"n={n} soal={N} salah={salah} calon rata2={cc/N:.0f} dari {n*2**(n-1)}",flush=True)
