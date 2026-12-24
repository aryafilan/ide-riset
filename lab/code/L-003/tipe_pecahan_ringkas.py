"""LP tipe versi ringkas (setara dengan tipe_pecahan.py).
p_t(A), A himpunan bagian {t..m}: monoton, p_t(A)+p_t({t..m}\\A)>=1; x_t(S)>=p_t(S n {t..m}); x_t(S)>=x_{t-1}(S).
Pakai: m benih awal batas_detik [berkas_awal_c dipisah koma]"""
import sys,time
import numpy as np
from scipy.optimize import linprog, minimize
METODE='highs-ipm'
from scipy.sparse import csr_matrix, vstack, hstack
def bangun(m):
    n=1<<m; off=[];tot=n*m
    for t in range(m): off.append(tot); tot+=1<<(m-t)
    r=0;R=[];C=[];V=[];b=[]
    def tambah(*p,rhs=0):
        nonlocal r
        for c,v in p:R.append(r);C.append(c);V.append(v)
        b.append(rhs);r+=1
    for t in range(m):
        k=m-t;N=1<<k
        for A in range(N):
            if A<=N-1-A: tambah((off[t]+A,-1),(off[t]+N-1-A,-1),rhs=-1)
            for j in range(k):
                if not A>>j&1: tambah((off[t]+A,1),(off[t]+(A|1<<j),-1))
        for S in range(n):
            tambah((off[t]+(S>>t),1),(t*n+S,-1))
            if t: tambah(((t-1)*n+S,1),(t*n+S,-1))
    return csr_matrix((V,(R,C)),shape=(r,tot+1)),np.array(b,float),tot
def nilai(c,P):
    A,b,tot=P;m=len(c);n=1<<m
    M=np.array([[S>>j&1 for S in range(n)] for j in range(m)],float)
    r=np.concatenate([np.tile(np.arange(n),m),np.arange(n)]);k=np.concatenate([np.arange(n*m),np.full(n,tot)])
    v=np.concatenate([np.repeat(c,n),-(c@M)])
    B=csr_matrix((v,(r,k)),shape=(n,tot+1));o=np.zeros(tot+1);o[-1]=1
    s=linprog(o,A_ub=vstack([A,B]).tocsr(),b_ub=np.concatenate([b,np.zeros(n)]),bounds=(0,None),method=METODE)
    w=-s.ineqlin.marginals[-n:];X=s.x[:n*m].reshape(m,n)
    return s.fun,w,X,M,s.x
if __name__=='__main__':
    m,seed,reps=map(int,sys.argv[1:4]);lim=float(sys.argv[4]);P=bangun(m);rng=np.random.default_rng(seed);t0=time.time();best=0
    def fg(z):
        global best
        c=np.exp(z-z.max());F,w,X,M,_=nilai(c,P)
        if F>best+1e-6: best=F;print(m,round(F,7),(c/c.sum()).round(4).tolist(),round(time.time()-t0),flush=True)
        if time.time()-t0>lim: raise SystemExit
        return -F,-((X-F*M)@w)*c
    for r in range(reps):
        z=np.cumsum(-rng.random(m)*(0.2 if r==0 else 1))
        if len(sys.argv)>5 and r==0: z=np.log(np.array(list(map(float,sys.argv[5].split(',')))))
        minimize(fg,z,jac=True,method='L-BFGS-B',options=dict(maxiter=80))
