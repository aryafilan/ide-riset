"""Telaah terpisah Teorema 12 (tanpa solver, bilangan bulat).
Titik LP layak acak pada kisi 1/K; status tengah acak dicapai lewat pivot dengan r apa pun
(juga di luar sebaran algoritma). Untuk setiap status dihitung EKSAK
   sum_p E_r[ biaya - 3*suku LP ]  atas pasangan yang diputus pada langkah itu.
Harus <= 0. Versi parsial menambah d_ij+d_ji>=1 dan memeriksa antisimetri."""
import random, sys
from fractions import Fraction as Fr
def titik(n,K,parsial,rng):
    m=rng.choice([0,1,2])
    def v():
        if m==0: return rng.randint(0,K)
        if m==1: return rng.choice([K//3-1,K//3,K//3+1,2*K//3-1,2*K//3,2*K//3+1,K])
        return rng.randint(K//4,K)
    d=[[0 if i==j else v() for j in range(n)] for i in range(n)]
    while True:
        for k in range(n):
            for i in range(n):
                for j in range(n):
                    d[i][j]=min(d[i][j],d[i][k]+d[k][j])
        if parsial and any(d[i][j]+d[j][i]<K for i in range(n) for j in range(i)): return None
        return d
def langkah(p,V,st,d,K,r2):      # r = r2/(2K), dipilih di tengah selang sehingga tak pernah seri
    O={k for k in V if k!=p and (st[p,k]==1 or (st[p,k]==0 and 2*d[p][k]<r2))}
    I={k for k in V if k!=p and (st[k,p]==1 or (st[k,p]==0 and 2*d[k][p]<2*K-r2))}
    baru={}
    def put(x,y,s):
        t=st[x,y]
        assert t in(0,s),"pertentangan"
        assert baru.get((x,y),s)==s,"pertentangan satu pivot"
        if t==0: baru[x,y]=s
    for k in V:
        if k!=p: put(p,k,1 if k in O else -1); put(k,p,1 if k in I else -1)
    for x in V:
        for y in V:
            if x==y or p in(x,y): continue
            if x in I and y in O: put(x,y,1)
            if (x in O and y not in O) or (y in I and x not in I): put(x,y,-1)
    return baru
def main():
    rng=random.Random(20261229); K=12; hasil={}
    for parsial in(False,True):
        kasus=0; maks=Fr(-10**9); status=0; tak=0
        while kasus<6000:
            n=rng.choice([3,4,5,6]); d=titik(n,K,parsial,rng)
            if d is None: continue
            kasus+=1
            q=rng.random(); A={(i,j) for i in range(n) for j in range(n) if i!=j and rng.random()<q}
            if rng.random()<.5:  # lawan: jenis busur menurut d
                A={(i,j) for i in range(n) for j in range(n) if i!=j and d[i][j]*2<K+rng.randint(-3,3)}
            V=list(range(n)); st={(i,j):0 for i in V for j in V if i!=j}; akhir=dict(st)
            while len(V)>1:
                tot=0
                for p in V:
                    for r2 in range(1,2*K,2):
                        if K*2<3*r2<4*K: continue          # r di (1/3,2/3) dilewati
                        for e,s in langkah(p,V,st,d,K,r2).items():
                            x=d[e[0]][e[1]]
                            if e in A: tot+=(K if s==-1 else 0)-3*x
                            else: tot+=(K if s==1 else 0)-3*(K-x)
                status+=1; maks=max(maks,Fr(tot,K)); assert tot<=0,(d,A,st,tot)
                p=rng.choice(V); b=langkah(p,V,st,d,K,rng.randrange(1,2*K,2))
                st.update(b); V.remove(p)
            for i in range(n):
                for j in range(n):
                    if i==j: continue
                    assert st[i,j]!=0
                    if parsial: assert not(st[i,j]==1==st[j,i])
                    for k in range(n):
                        if len({i,j,k})==3 and st[i,j]==1==st[j,k]: assert st[i,k]==1
        print("parsial" if parsial else "prapeurutan",": titik LP",kasus,"; status",status,"; nilai terbesar",maks,"; pelanggaran 0")
main()
