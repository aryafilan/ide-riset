"""Harga ketersarangan pecahan (LP) pada graf bipartit berbobot; pendakian acak atas waktu sisi dan bobot.
Pembanding: s_m = 1/(1-(1-1/m)^m), nilai pada bintang."""
import sys,random,math,itertools
import numpy as np
from scipy.optimize import linprog
a,b,m,seed,reps,its=map(int,sys.argv[1:7]);random.seed(seed);n=a+b
def tau(w,T,j):
    best=9e9
    for S in range(1<<a):
        c=sum(w[i] for i in range(a) if S>>i&1)
        for q in range(b):
            if any(T[i][q]<=j and not S>>i&1 for i in range(a)):c+=w[a+q]
        best=min(best,c)
    return best
def harga(w,T):
    A=[];B=[];N=n*m+1
    for j in range(m):
        t=tau(w,T,j+1)
        if t<=0:continue
        r=np.zeros(N)
        for v in range(n):r[j*n+v]=w[v]/t
        r[-1]=-1;A.append(r);B.append(0)
        if j:
            for v in range(n):
                r=np.zeros(N);r[(j-1)*n+v]=1;r[j*n+v]=-1;A.append(r);B.append(0)
        else: pass
    for i in range(a):
        for q in range(b):
            t=T[i][q]
            if t<=m:
                r=np.zeros(N);r[(t-1)*n+i]=-1;r[(t-1)*n+a+q]=-1;A.append(r);B.append(-1)
    c=np.zeros(N);c[-1]=1
    return linprog(c,A_ub=np.array(A),b_ub=B,bounds=(0,None),method='highs').fun
best=0
for _ in range(reps):
    w=[math.exp(2*random.random()) for _ in range(n)];T=[[random.randint(1,m+1) for _ in range(b)] for _ in range(a)];T[0][0]=1
    cur=harga(w,T)
    for it in range(its):
        ow,oT=w[:],[r[:] for r in T]
        if random.random()<.3:T[random.randrange(a)][random.randrange(b)]=random.randint(1,m+1)
        else:
            s=10**(-3*random.random());w=[x*math.exp(s*random.gauss(0,1)) if random.random()<.5 else x for x in w]
        if all(t>1 for r in T for t in r): w,T=ow,oT;continue
        h=harga(w,T);temp=.01*1e-4**(it/its)
        if h>=cur or random.random()<math.exp((h-cur)/temp):cur=h
        else:w,T=ow,oT
    if cur>best:best=cur;arg=([round(x,3) for x in w],T)
print(a,b,m,round(best,5),'bintang:',round(1/(1-(1-1/m)**m),5),arg,flush=True)
