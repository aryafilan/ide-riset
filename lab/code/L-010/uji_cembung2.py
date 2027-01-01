"""Proposisi 8: daerah layak cembung <=> (w_n>=1/2 atau w_1>=..>=w_{n-1}) dan (w_1>=1/2 atau w_2<=..<=w_n).
Arah gagal diuji dengan penyangkal tersusun; arah cembung dengan pencarian acak titik batas."""
import numpy as np
rng=np.random.default_rng(2); eps=.1
def f(x,w):
    y=np.sort(x)[::-1]; g=w@y; return max(y[0]-g,g-y[-1])
def pred(w):
    u=w[:-1]; z=w[1:]
    return (w[-1]>=.5 or np.all(np.diff(u)<=1e-12)) and (w[0]>=.5 or np.all(np.diff(z)>=-1e-12))
def witness(w):
    n=len(w); W=np.cumsum(w)[:-1]
    for a,viol in ((W,lambda j:w[j]<w[j+1]-1e-12 and j<=n-3),(1-W,lambda j:w[j]>w[j+1]+1e-12 and j>=1)):
        big=int(np.argmax(a))
        if a[big]<=.5: continue
        for j in range(n-1):
            if not viol(j): continue
            for s in (.1,.01,.001,1e-4):
                d=np.zeros(n-1); d[big]=1; d[j]+=s; d*=eps/(a@d)
                y=np.r_[np.cumsum(d[::-1])[::-1],0]; x=y.copy(); x[[j,j+1]]=x[[j+1,j]]
                if f(y,w)<=eps+1e-13 and f((x+y)/2,w)>eps+1e-10: return True
    return False
cnt={}
for it in range(3000):
    n=int(rng.integers(3,8)); k=it%5
    if k==0: w=np.sort(rng.random(n))[::-1]
    elif k==1: w=np.sort(rng.random(n))
    elif k==2: w=np.r_[rng.random(),np.full(n-2,.2*rng.random()),rng.random()]
    elif k==3: w=np.sort(rng.random(n))[::-1]; w[0]+=w.sum()
    else: w=rng.random(n)
    w/=w.sum(); p=pred(w)
    if p:
        bad=False
        for _ in range(300):
            a=rng.normal(size=n); b=a[rng.permutation(n)] if rng.random()<.5 else rng.normal(size=n)
            a=a*eps/f(a,w); b=b*eps/f(b,w); bad|=f((a+b)/2,w)>eps+1e-10
        r=not bad
    else: r=not witness(w)
    cnt[(bool(p),bool(r))]=cnt.get((bool(p),bool(r)),0)+1
print("(syarat terpenuhi, tampak cembung):",cnt)
