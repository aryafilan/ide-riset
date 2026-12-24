"""Uji Teorema 7 (aturan mayoritas): rantai sah, sum c_j w(D_j) <= 2 sum c_j tau_j, pada graf umum acak.
Selain itu catat rasio terhadap optimum rantai (tidak perlu untuk bukti)."""
import random
random.seed(7);mx=0;N=20000
for _ in range(N):
    n=random.randint(2,7);m=random.randint(1,5)
    w=[random.randint(1,9) for _ in range(n)];c=[random.random()**3+1e-6 for _ in range(m)]
    e=[(a,b,random.randint(0,m)) for a in range(n) for b in range(a)]
    C=[];tau=[]
    for j in range(m):
        best=None
        for S in range(1<<n):
            if all(S>>a&1 or S>>b&1 for a,b,t in e if t<=j):
                z=sum(w[v] for v in range(n) if S>>v&1)
                if best is None or z<best[0]:best=(z,S)
        tau.append(best[0]);C.append(best[1])
    D=0;tot=0
    for i in range(m):
        tail=sum(c[i:])
        for v in range(n):
            if 2*sum(c[j] for j in range(i,m) if C[j]>>v&1)>=tail-1e-12:D|=1<<v
        assert all(D>>a&1 or D>>b&1 for a,b,t in e if t<=i)
        tot+=c[i]*sum(w[v] for v in range(n) if D>>v&1)
    d=sum(x*y for x,y in zip(c,tau))
    if d>0: mx=max(mx,tot/d);assert tot<=2*d+1e-9
print(N,'percobaan lolos; rasio terbesar',round(mx,4))
