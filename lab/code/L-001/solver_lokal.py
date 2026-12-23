import numpy as np, itertools, warnings, time
from scipy.optimize import minimize
warnings.filterwarnings('ignore')
rng=np.random.default_rng(1)
# T2: single-start local solvers on max R (Euclid, box+sum) vs multistart
def R(w,x): 
    m=np.sqrt((w*w*x*x).sum());p=np.sqrt((w*w*(1-x)**2).sum()); return m/(m+p+1e-300)
def feas(l,h):
    w=l+rng.random(len(l))*(h-l)
    for _ in range(200):
        w=np.clip(w+(1-w.sum())/len(l),l,h)
    return w
def slsqp(x,l,h,w0,s):
    r=minimize(lambda w:-s*R(w,x),w0,method='SLSQP',bounds=list(zip(l,h)),constraints={'type':'eq','fun':lambda w:w.sum()-1},options={'maxiter':300,'ftol':1e-12})
    w=np.clip(r.x,l,h); return (s*R(w,x) if abs(w.sum()-1)<1e-7 else -9)
def cob(x,l,h,w0,s):
    n=len(x); f=lambda z:np.append(z,1-z.sum())
    cons=[{'type':'ineq','fun':lambda z:f(z)-l},{'type':'ineq','fun':lambda z:h-f(z)}]
    r=minimize(lambda z:-s*R(f(z),x),w0[:-1],method='COBYLA',constraints=cons,options={'maxiter':5000,'tol':1e-9})
    w=f(r.x); return s*R(w,x) if (w>=l-1e-6).all() and (w<=h+1e-6).all() else -9
for n,typ in [(4,'het'),(6,'het'),(10,'het'),(8,'zero')]:
    N=60;g=[]
    for _ in range(N):
        x=rng.random(n);s=rng.choice([1,-1])
        c=rng.dirichlet(np.ones(n)*2)
        l=np.zeros(n) if typ=='zero' else c*rng.random(n)*.5
        h=np.minimum(1,c*(1+3*rng.random(n))) if typ!='zero' else np.full(n,2.2/n)
        w0=c if typ!='zero' else np.full(n,1/n)
        a=slsqp(x,l,h,w0,s)
        B=max([a]+[slsqp(x,l,h,feas(l,h),s) for _ in range(12)])
        g.append(B-a)
    g=np.array(g); print('T2',n,typ,'SLSQP fail>1e-3',(g>1e-3).mean(),'max',g.max().round(4),flush=True)
