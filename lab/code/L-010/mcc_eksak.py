"""L-010: OWA-MCC eksak untuk n kecil lewat enumerasi permutasi + LP.
Masalah: min sum_k c_k |x_k-o_k|  s.t. x in [0,1]^n,
  y = x terurut turun, g = sum_j w_j y_j,  y_1 - g <= eps,  g - y_n <= eps.
Untuk permutasi tetap (posisi j <- pakar p[j]) masalahnya LP.
"""
import itertools, numpy as np
from scipy.optimize import linprog

def lp_perm(o, c, w, eps, p):
    n = len(o)
    # variabel: y_1..y_n, t_1..t_n  (t_j >= |y_j - o_{p[j]}|)
    N = 2*n
    cost = np.zeros(N); 
    for j in range(n): cost[n+j] = c[p[j]]
    A=[];b=[]
    for j in range(n):
        r=np.zeros(N); r[j]=1; r[n+j]=-1; A.append(r); b.append(o[p[j]])
        r=np.zeros(N); r[j]=-1; r[n+j]=-1; A.append(r); b.append(-o[p[j]])
    for j in range(n-1):
        r=np.zeros(N); r[j+1]=1; r[j]=-1; A.append(r); b.append(0)
    r=np.zeros(N); r[:n]=-np.array(w); r[0]+=1; A.append(r); b.append(eps)   # y1-g<=eps
    r=np.zeros(N); r[:n]=np.array(w); r[n-1]-=1; A.append(r); b.append(eps)  # g-yn<=eps
    bounds=[(0,1)]*n+[(0,None)]*n
    res=linprog(cost,A_ub=np.array(A),b_ub=np.array(b),bounds=bounds,method='highs')
    return (res.fun, res.x[:n]) if res.status==0 else (np.inf,None)

def exact(o,c,w,eps):
    n=len(o); best=(np.inf,None,None)
    for p in itertools.permutations(range(n)):
        v,y=lp_perm(o,c,w,eps,p)
        if v<best[0]-1e-12: best=(v,y,p)
    return best

def ordered(o,c,w,eps):
    p=tuple(sorted(range(len(o)),key=lambda k:-o[k]))
    return lp_perm(o,c,w,eps,p)[0]
