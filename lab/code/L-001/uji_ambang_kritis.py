"""Uji keras Teorema 5: cari margin kritis eta* = maks (C'_k - C'_i), C'=a.u/((a+b).u), dengan SEMUA rusuk P,
lalu minta algoritma rusuk proyeksi menjawab tepat di bawah dan di atas eta*."""
import numpy as np
from kotak_linear_eksak import all_edges, shadow
rng=np.random.default_rng(7)
def Mshift(xk,xi,e):
    Dk=xk**2+(1-xk)**2; Di=xi**2+(1-xi)**2
    return np.array([xk**2-e*Dk,Dk,xi**2,Di])
for n,N in ((5,200),(6,150),(7,80),(8,30)):
    salah=pecahan=0
    for it in range(N):
        c=rng.dirichlet(np.ones(n)*2); l=c*rng.random(n); h=np.minimum(1,c*(1+3*rng.random(n)))
        xk,xi=rng.random((2,n))
        lo,hi=-1.,1.
        for _ in range(34):
            m=(lo+hi)/2
            if all_edges(Mshift(xk,xi,m),l,h)[0]>0: lo=m
            else: hi=m
        e=(lo+hi)/2
        if not shadow(Mshift(xk,xi,e-1e-6),l,h)[0]>0: salah+=1
        if shadow(Mshift(xk,xi,e+1e-6),l,h)[0]>0: salah+=1
        # pembanding: sampel acak titik sudut-campuran tidak boleh melampaui eta*
        for _ in range(300):
            u=l+rng.random(n)*(h-l)
            for _ in range(60): u=np.clip(u+(1-u.sum())/n,l,h)
            if abs(u.sum()-1)<1e-9:
                g=(xk**2@u)/((xk**2+(1-xk)**2)@u)-(xi**2@u)/((xi**2+(1-xi)**2)@u)
                if g>e+1e-7: pecahan+=1
    print(f"n={n} soal={N} jawaban salah di eta*-1e-6 atau eta*+1e-6: {salah}; sampel melampaui eta*: {pecahan}",flush=True)
