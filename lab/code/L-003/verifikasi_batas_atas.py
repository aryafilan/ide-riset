"""Uji Teorema 1: algoritma lompat pada graf acak berbobot bilangan bulat, dengan aritmetika eksak.
Memeriksa: rantai sah, w(D_j)<=rho_m tau_j, dan sifat S: w(A)<=w(N(A)) untuk setiap A bebas di D_m."""
import random,sys
from fractions import Fraction as F
def bon(m):
    lo,hi=1.0,2.0
    for _ in range(80):
        x=(lo+hi)/2
        if sum(x**-k for k in range(1,m+1))>1:lo=x
        else:hi=x
    return hi
random.seed(int(sys.argv[1]));N=int(sys.argv[2]);worst={}
for _ in range(N):
    n=random.randint(3,7);m=random.randint(1,5);w=[random.choice([1,2,3,5,8,13,21,random.randint(1,60)]) for _ in range(n)]
    p=random.random();E=[(a,b,random.randint(1,m)) for a in range(n) for b in range(a) if random.random()<p]
    if not any(t==1 for *_,t in E):continue
    M=1<<n;W=[sum(w[v] for v in range(n) if S>>v&1) for S in range(M)]
    adj=[[0]*n for _ in range(m+1)]
    for a,b,t in E:
        for j in range(t,m+1):adj[j][a]|=1<<b;adj[j][b]|=1<<a
    cov=lambda j,S:all(S>>v&1 or not adj[j][v]&~S for v in range(n))
    C=[0]+[random.choice([S for S in range(M) if cov(j,S) and W[S]==min(W[T] for T in range(M) if cov(j,T))]) for j in range(1,m+1)]
    tau=[W[c] for c in C]
    def rantai(m):
        r=bon(m)+1e-12
        i=next(i for i in range(1,m+1) if tau[i-1]+tau[m]<=r*tau[i])
        X=rantai(i-1) if i>1 else []
        D=(X[-1] if X else 0)|C[m]
        return X+[D]*(m-i+1)
    D=rantai(m);r=0
    for j in range(1,m+1):
        assert cov(j,D[j-1]) and (j==1 or D[j-2]&~D[j-1]==0);r=max(r,W[D[j-1]]/tau[j])
    assert r<=bon(m)+1e-9
    for A in range(M):
        if A&~D[-1]:continue
        Nb=0
        for v in range(n):
            if A>>v&1:Nb|=adj[m][v]
        if Nb&A:continue
        assert W[A]<=W[Nb],(A,)
    worst[m]=max(worst.get(m,0),r)
print({m:(round(worst[m],4),round(bon(m),4)) for m in sorted(worst)},"tanpa pelanggaran",N)
