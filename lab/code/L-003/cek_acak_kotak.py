"""Pemeriksa bebas (sesi 23.32 WIB): pada 1500 titik acak di kotak R, LP <= rumus <= alpha_3."""
import numpy as np, tipe_pecahan_ringkas as T
T.METODE='highs-ds';P=T.bangun(3);r=np.random.default_rng(5);mx=-1;eq=0;mg=9
for _ in range(1500):
    a=r.uniform(1.4,2);b=r.uniform(1.5,2.1)
    R=(a+b+1)**2*(a*a+a*b+2*a+b)/(a**4+2*a**3*b+3*a**3+2*a*a*b*b+5*a*a*b+4*a*a+a*b**3+4*a*b*b+5*a*b+2*a+b**3+b*b+b)
    F=T.nilai([1,a,b],P)[0];mx=max(mx,F-R);eq+=abs(F-R)<1e-9;mg=min(mg,1.42368756378227-R)
print('maks LP-rumus',mx,'proporsi sama',eq/1500,'min alpha_3-rumus',mg)
