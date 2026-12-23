import numpy as np, itertools, warnings, time
from scipy.optimize import minimize
warnings.filterwarnings('ignore')
rng=np.random.default_rng(1)
# T1: independent-set reduction. criterion 0 share w0=1/2, a=(1/2)/k. A=midpoint.
# check algebra exactly over candidate binary points + random non-binary points never feasible
from fractions import Fraction as Fr
def redcheck(n,E,k):
    a=Fr(1,2*k); w0=Fr(1,2)
    # force: sum wj^2 >= k a^2 ; edges wj^2+wk^2 <= a^2 ; as rows c.u<=0, scaled to |c|<=1
    rows=[]
    r=[Fr(-1)]*(n+1); r[0]=k*a*a/(w0*w0); rows.append(r)
    for i,j in E:
        r=[Fr(0)]*(n+1); r[i+1]=r[j+1]=Fr(1); r[0]=-a*a/(w0*w0); rows.append(r)
    assert all(abs(c)<=1 for r in rows for c in r)
    X=[[(1+c)/2 for c in r] for r in rows]
    def best(w):   # is midpoint A ranked first?
        for x in X:
            m=sum(wi*wi*xi*xi for wi,xi in zip(w,x)); p=sum(wi*wi*(1-xi)**2 for wi,xi in zip(w,x))
            if m>p: return False
        return True
    ex=any(all(not(i in T and j in T) for i,j in E) for T in itertools.combinations(range(n),k))
    ok=any(best([w0]+[a if i in T else Fr(0) for i in range(n)]) for T in itertools.combinations(range(n),k))
    # random non-binary rational feasible weights must violate
    for _ in range(20):
        d=[Fr(int(v),1) for v in rng.integers(1,9,n)]; s=sum(d); w=[v/s*Fr(1,2) for v in d]
        if max(w)<=a and any(v not in(0,a) for v in w): assert not best([w0]+w)
    return ex==ok
c=0
for _ in range(300):
    n=int(rng.integers(3,8));k=int(rng.integers(2,n)); E=[e for e in itertools.combinations(range(n),2) if rng.random()<.45]
    assert redcheck(n,E,k); c+=1
print('T1 reduction ok',c)
