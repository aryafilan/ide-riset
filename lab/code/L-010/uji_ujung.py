"""Proposisi 4: bobot w = konstan t di tengah, bebas pada a posisi teratas dan b terbawah.
Algoritma: tebak pakar teratas (berurutan) dan terbawah, sisanya satu blok -> LP.
Dibandingkan dengan enumerasi penuh (mcc_eksak.exact)."""
import itertools, numpy as np
from scipy.optimize import linprog
from mcc_eksak import exact
def lp_tb(o,c,w,eps,top,bot,mid):
    n=len(o); a=len(top); b=len(bot)
    # variabel x_1..x_n, s_1..s_n
    N=2*n; cost=np.r_[np.zeros(n),c]; A=[];B=[]
    def row(): return np.zeros(N)
    for k in range(n):
        r=row(); r[k]=1; r[n+k]=-1; A.append(r); B.append(o[k])
        r=row(); r[k]=-1; r[n+k]=-1; A.append(r); B.append(-o[k])
    order=list(top)   # posisi 1..a
    for i in range(a-1):
        r=row(); r[order[i+1]]=1; r[order[i]]=-1; A.append(r); B.append(0)
    for i in range(b-1):  # bot[0] posisi n-b+1 ... bot[-1] posisi n
        r=row(); r[bot[i+1]]=1; r[bot[i]]=-1; A.append(r); B.append(0)
    lowtop = top[-1] if a else None; hibot = bot[0] if b else None
    for m in mid:
        if a: r=row(); r[m]=1; r[lowtop]=-1; A.append(r); B.append(0)
        if b: r=row(); r[hibot]=1; r[m]=-1; A.append(r); B.append(0)
    if a and b and not mid:
        r=row(); r[hibot]=1; r[lowtop]=-1; A.append(r); B.append(0)
    # g linear
    gv=np.zeros(n)
    for i,k in enumerate(top): gv[k]+=w[i]
    for m in mid: gv[m]+=w[a]   # konstan tengah
    for i,k in enumerate(bot): gv[k]+=w[n-b+i]
    ymax = top[0] if a else None; ymin = bot[-1] if b else None
    # y1 - g <= eps ; g - yn <= eps ; bila a=0 / b=0 perlu x_k - g<=eps utk semua k (aman: tambahkan semua)
    for k in range(n):
        r=row(); r[:n]=-gv; r[k]+=1; A.append(r); B.append(eps)
        r=row(); r[:n]=gv; r[k]-=1; A.append(r); B.append(eps)
    res=linprog(cost,A_ub=np.array(A),b_ub=np.array(B),bounds=[(0,1)]*n+[(0,None)]*n,method='highs')
    return res.fun if res.status==0 else np.inf
def alg(o,c,w,eps,a,b):
    n=len(o); best=np.inf; E=range(n)
    for top in itertools.permutations(E,a):
        rest=[k for k in E if k not in top]
        for bot in itertools.permutations(rest,b):
            mid=[k for k in rest if k not in bot]
            best=min(best,lp_tb(o,c,w,eps,list(top),list(bot),mid))
    return best
rng=np.random.default_rng(3); worst=0; N=0
for it in range(150):
    n=int(rng.integers(4,7)); a=int(rng.integers(0,3)); b=int(rng.integers(0,3))
    if a+b>n-1: continue
    t=rng.random(); w=np.full(n,t); w[:a]=rng.random(a)*2; w[n-b:]=rng.random(b)*2; w/=w.sum()
    o=rng.random(n); c=rng.choice([1,10,100],n)*rng.random(n); eps=rng.uniform(.03,.2)
    e=exact(o,c,w,eps)[0]; g=alg(o,c,w,eps,a,b); N+=1
    worst=max(worst,abs(e-g))
print("instans",N,"selisih terbesar algoritma-ujung vs enumerasi",worst)
