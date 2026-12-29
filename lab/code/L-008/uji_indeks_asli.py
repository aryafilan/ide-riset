"""L-008, sesi 2026-12-29 17.32 WIB. Indeks berbasis sentroid dengan ybar versi asli
(fungsi invers): ybar=(a+2b+2c+d)/(3(a+b+c+d)); segitiga b=c: (a+4b+c)/(3(a+2b+c)). Eksak."""
import random
from fractions import Fraction as Fr
rng=random.Random(9)
def xb(a,b,c,d): return Fr(c*c+c*d+d*d-a*a-a*b-b*b)/(3*(c+d-a-b))
def yb(a,b,c,d): return Fr(a+2*b+2*c+d)/(3*(a+b+c+d))
idx={"Chu-Tsao xbar*ybar":lambda p:xb(*p)*yb(*p),"Cheng xbar^2+ybar^2":lambda p:xb(*p)**2+yb(*p)**2}
def acak(tri,s):
    while True:
        v=sorted(rng.randint(0,12) for _ in range(4))
        if tri: v[2]=v[1]
        if v[2]+v[3]>v[0]+v[1]: return [Fr(x,s) for x in v]
for nama,F in idx.items():
    for tri in(True,False):
        for s in(1,12):
            qc=qv=geser=komp=0; saksi=None
            for _ in range(30000):
                x,y=acak(tri,s),acak(tri,s); w=Fr(rng.randint(1,5),6); z=[w*i+(1-w)*j for i,j in zip(x,y)]
                fx,fy,fz=F(x),F(y),F(z)
                if fz<min(fx,fy):
                    qc+=1; saksi=saksi or (list(map(str,x)),list(map(str,y)),str(w))
                qv+=fz>max(fx,fy)
                e=Fr(1,50*s); geser+=F([t+e for t in x])<=fx
                i=rng.randrange(3 if tri else 4); u=x[:]
                if tri:
                    if i==1: u[1]=u[2]=min(x[1]+e,x[3])
                    else: j=3 if i==2 else 0; u[j]=x[3]+e if j==3 else min(x[0]+e,x[1])
                else: u[i]=x[3]+e if i==3 else min(x[i]+e,x[i+1])
                if u[2]+u[3]>u[0]+u[1]: komp+=F(u)<fx
            print(nama,"segitiga" if tri else "trapesium","skala 1/%d"%s,": langgar kuasi-cekung",qc,"kuasi-cembung",qv,"turun saat digeser",geser,"turun per komponen",komp,saksi or "")
