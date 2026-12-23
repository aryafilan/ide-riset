"""Teorema 5 (modified TOPSIS, bobot kotak berjumlah satu, dua alternatif).
Memutuskan apakah ada u di P={l<=u<=h, sum u=1} dengan C_k(u) > C_i(u), hanya dengan memeriksa
rusuk P yang mungkin menjadi rusuk proyeksi P ke R^4. Pembanding: seluruh rusuk P (eksponensial).
Aritmetika: float64; pasangan bernilai |maks| < TOL dilaporkan terpisah sebagai seri."""
import numpy as np, itertools, sys, time
TOL=1e-10
def forms(xk,xi): return np.array([xk**2,(1-xk)**2,xi**2,(1-xi)**2])   # ak,bk,ai,bi
def edge_max(M,base,r,s,l,h):
    """base: koordinat selain r,s sudah di batas. Maks f sepanjang rusuk u_r+u_s tetap; None jika kosong."""
    rest=1-base.sum()
    lo=max(l[r],rest-h[s]); hi=min(h[r],rest-l[s])
    if lo>hi+1e-13: return None
    p=base.copy(); p[r]=0; p[s]=rest
    d=M[:,r]-M[:,s]; c=M@p
    A=d[0]*d[3]-d[2]*d[1]; B=c[0]*d[3]+d[0]*c[3]-c[2]*d[1]-d[2]*c[1]; C=c[0]*c[3]-c[2]*c[1]
    ts=[lo,hi]
    if abs(A)>1e-15 and lo<-B/(2*A)<hi: ts.append(-B/(2*A))
    return max(A*t*t+B*t+C for t in ts)
def all_edges(M,l,h):
    n=len(l); best=-9; cnt=0
    for r,s in itertools.combinations(range(n),2):
        O=[j for j in range(n) if j not in(r,s)]
        for bits in itertools.product((0,1),repeat=n-2):
            b=np.zeros(n); b[O]=np.where(bits,h[O],l[O])
            v=edge_max(M,b,r,s,l,h)
            if v is not None: cnt+=1; best=max(best,v)
    return best,cnt
def patterns(M,r,s):
    """Pola tanda y.(q_j-q_r), j selain r,s, untuk y generik di R^4 dengan y.(q_r-q_s)=0."""
    n=M.shape[1]; O=[j for j in range(n) if j not in(r,s)]
    _,_,V=np.linalg.svd((M[:,r]-M[:,s])[None,:]); N=V[1:]            # basis ruang 3 dimensi
    Q=(N@(M[:,O]-M[:,[r]])).T; out=set()
    m=len(O)
    for a,b in itertools.combinations(range(m),2):
        y=np.cross(Q[a],Q[b]); g=(Q@y)>0
        for ey in (0,1):
            z=g if ey else ~g
            for ea,eb in itertools.product((False,True),repeat=2):
                w=z.copy(); w[a]=ea; w[b]=eb; out.add(tuple(w))
    return O,out
def shadow(M,l,h):
    n=len(l); best=-9; cnt=0
    for r,s in itertools.combinations(range(n),2):
        O,pat=patterns(M,r,s)
        for w in pat:
            b=np.zeros(n); b[O]=np.where(w,h[O],l[O])
            v=edge_max(M,b,r,s,l,h)
            if v is not None: cnt+=1; best=max(best,v)
    return best,cnt
if __name__=="__main__":
    rng=np.random.default_rng(20261223)
    for n,N in ((5,400),(6,300),(7,150),(8,60),(9,20)):
        ya=tidak=seri=beda=0; ca=cs=0
        for _ in range(N):
            # pasangan dibuat dekat supaya jawaban tidak sepele
            c=rng.dirichlet(np.ones(n)*2); l=c*rng.random(n); h=np.minimum(1,c*(1+3*rng.random(n)))
            xi=rng.random(n); xk=np.clip(xi+rng.normal(0,.35,n),0,1)
            M=forms(xk,xi); M0=M@c
            # geser k supaya kalah tipis di bobot tengah c
            for _ in range(60):
                if M0[0]*M0[3]-M0[2]*M0[1] < -0.002: break
                xk=np.clip(xk-0.01,0,1); M=forms(xk,xi); M0=M@c
            A,na=all_edges(M,l,h); S,ns=shadow(M,l,h); ca+=na; cs+=ns
            if abs(A)<TOL or abs(S)<TOL: seri+=1
            elif (A>0)!=(S>0): beda+=1; print("BEDA",n,A,S)
            elif A>0: ya+=1
            else: tidak+=1
        print(f"n={n} soal={N} ya={ya} tidak={tidak} seri={seri} beda={beda} rusuk P rata2={ca/N:.0f} rusuk calon rata2={cs/N:.0f}",flush=True)
    for n in (10,15,20):
        x=rng.random((2,n)); l=np.zeros(n); h=np.full(n,2.5/n); t=time.time()
        b,c=shadow(forms(*x),l,h); print(f"n={n} calon={c} dari C(n,2)2^(n-2)={n*(n-1)//2*2**(n-2)} waktu={time.time()-t:.1f}s",flush=True)
