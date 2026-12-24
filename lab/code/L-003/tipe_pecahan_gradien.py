"""Versi bergradien dari tipe_pecahan.py untuk m lebih besar. Pakai: m benih awal [batas_detik]"""
import sys,time
import numpy as np
from scipy.optimize import minimize
from tipe_pecahan import siapkan,nilai
m,seed,reps=map(int,sys.argv[1:4]);lim=float(sys.argv[4]) if len(sys.argv)>4 else 1e9
P=siapkan(m);n=1<<m;rng=np.random.default_rng(seed);t0=time.time();best=0
M=np.array([[S>>j&1 for S in range(n)] for j in range(m)],float)
def fg(z):
    global best
    c=np.exp(z-z.max());s=nilai(c,P,True);w=-s.ineqlin.marginals[-n:];X=s.x[:-1].reshape(m,n);F=s.fun
    if F>best+1e-6: best=F;print(m,round(F,7),(c/c.sum()).round(4).tolist(),round(time.time()-t0),flush=True)
    if time.time()-t0>lim: raise SystemExit
    return -F,-((X-F*M)@w)*c
for r in range(reps):
    z=np.cumsum(-rng.random(m)*(0.2 if r==0 else 1))
    minimize(fg,z,jac=True,method='L-BFGS-B',options=dict(maxiter=60))
