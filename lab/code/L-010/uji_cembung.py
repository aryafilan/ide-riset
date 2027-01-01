"""Uji Proposisi 2 (dugaan kelas cembung): daerah layak
F = {x: max_k|x_k-g(x)|<=eps}, g = OWA_w, cembung  <=>  w_2=...=w_{n-1} <= min(w_1,w_n).
Cari pasangan titik layak yang titik tengahnya tidak layak."""
import numpy as np
rng=np.random.default_rng(7)
def feas(x,w,eps):
    y=np.sort(x)[::-1]; g=w@y
    return y[0]-g<=eps+1e-12 and g-y[-1]<=eps+1e-12
def sample(n,w,eps,m=4000):
    P=[]
    while len(P)<m:
        base=rng.random(); x=base+rng.uniform(-2*eps,2*eps,n)
        if feas(x,w,eps): P.append(x)
    return P
def nonconvex(w,eps,trials=20000):
    n=len(w); P=sample(n,w,eps)
    for _ in range(trials):
        a,b=P[rng.integers(len(P))],P[rng.integers(len(P))]
        if not feas((a+b)/2,w,eps): return True
    return False
def predicted_convex(w,tol=1e-12):
    n=len(w); mid=w[1:n-1]
    if n<=2: return True
    return np.ptp(mid)<tol and mid[0]<=min(w[0],w[-1])+tol
res={(True,True):0,(True,False):0,(False,True):0,(False,False):0}; bad=[]
for it in range(400):
    n=rng.integers(3,7)
    if it%2==0:   # keluarga terprediksi cembung
        t=rng.random()*0.3; a,b=rng.random(2)
        w=np.r_[t+a,np.full(n-2,t),t+b]; w/=w.sum()
    else: w=rng.dirichlet(np.ones(n))
    pc=predicted_convex(w); nc=nonconvex(w,0.1)
    res[(pc, not nc)]+=1
    if pc==nc: bad.append(w)
print("(prediksi cembung, tampak cembung):",res)
print("ketidakcocokan:",len(bad)); 
for w in bad[:5]: print(np.round(w,4))
# kasus khusus: rata-rata terpangkas
for n in [4,5,6]:
    w=np.r_[0,np.full(n-2,1/(n-2)),0]; print("terpangkas n=",n,"tampak cembung:",not nonconvex(w,0.1))
