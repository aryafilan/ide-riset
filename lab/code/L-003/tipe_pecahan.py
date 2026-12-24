"""Harga pecahan terburuk f_m lewat reduksi tipe (Lema 6 pada catatan L-003).
Tipe S = himpunan taraf saat titik berada pada selimut minimum C_j. Sisi (S,T) hadir pada taraf t terkecil
dengan S u T memuat {t..m}. Untuk c tetap, nilai terburuk adalah LP:
 min F  s.t.  sum_j c_j x_j(S) <= F c(S),  x_j(S) naik pada j,  x_t(S)+x_t(T)>=1 untuk sisi pada taraf t.
Lalu dimaksimumkan atas c. Pakai: python3 tipe_pecahan.py m benih awal"""
import sys
import numpy as np
from scipy.optimize import linprog, minimize
from scipy.sparse import coo_matrix
def siapkan(m):
    n=1<<m; R=[];C=[];V=[];b=[];r=0
    ix=lambda j,S:j*n+S
    for S in range(n):
        for j in range(1,m):
            R+=[r,r];C+=[ix(j-1,S),ix(j,S)];V+=[1,-1];b.append(0);r+=1
        for T in range(S,n):
            u=S|T; t=m
            while t>0 and u>>(t-1)&1: t-=1
            if t<m:
                R.append(r);C.append(ix(t,S));V.append(-1)
                R.append(r);C.append(ix(t,T));V.append(-1);b.append(-1);r+=1
    return n,R,C,V,b,r
def nilai(c,P,lengkap=False):
    m=len(c);n,R,C,V,b,r=P
    R=list(R);C=list(C);V=list(V);b=list(b);N=n*m+1
    for S in range(n):
        for j in range(m): R.append(r);C.append(j*n+S);V.append(c[j])
        R.append(r);C.append(N-1);V.append(-sum(c[j] for j in range(m) if S>>j&1));b.append(0);r+=1
    o=np.zeros(N);o[-1]=1
    s=linprog(o,A_ub=coo_matrix((V,(R,C)),shape=(r,N)).tocsr(),b_ub=b,bounds=(0,None),method='highs')
    return s if lengkap else s.fun
if __name__=='__main__':
    m,seed,reps=map(int,sys.argv[1:4]);P=siapkan(m);rng=np.random.default_rng(seed)
    f=lambda z:-nilai(np.exp(z-z.max()),P)
    best=0
    for _ in range(reps):
        z=np.cumsum(-rng.random(m)*1.5)
        s=minimize(f,z,method='Nelder-Mead',options=dict(xatol=1e-7,fatol=1e-10,maxiter=150*m))
        if -s.fun>best+1e-8:
            best=-s.fun;c=np.exp(s.x);c/=c.sum();print(m,round(best,8),'c=',c.round(5),flush=True)
    s=nilai(c,P,True);n=1<<m
    w=-s.ineqlin.marginals[-n:]
    print('bintang',1/(1-(1-1/m)**m))
    for S in range(n):
        if w[S]>1e-9:print('tipe',[j+1 for j in range(m) if S>>j&1],'bobot',round(w[S],5),'x=',s.x[[j*n+S for j in range(m)]].round(4))
