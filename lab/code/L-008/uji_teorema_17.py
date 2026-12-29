"""Teorema 17: telaah numerik wakil, batas bawah, ambang f0, dan syarat bukti; juga telaah Teorema 16 (kappa<0)."""
import numpy as np
from scipy.optimize import brentq
from uji_harga_f import tabel,titik
S=(1+17**.5)/2; f1=(5-17**.5)/4
q=lambda f:(-(1+4*f)+np.sqrt(17-16*f+16*f*f))/4
rho=lambda f:1+2*q(f)
def luar(f): # kasus b+c>1
    k=q(f); c=(.5-f)/(1-f); return (2*(f+k)+(1-f-k)/(1-f))/(2*f+2*k*c)
f0=brentq(lambda f:luar(f)-rho(f),.01,.2); print("f0 =",f0,"rho(f0) =",rho(f0),"; 3-2f1-S =",3-2*f1-S)
F=np.linspace(1e-9,f1,200001); k=q(F); th=1-F-k; c=(.5-F)/(1-F)
print("syarat bukti pada (0,f1], semuanya harus >=0:",[float(v.min()) for v in (k-th,th,k-.5+F,rho(F)-2+F,S-rho(F),S-luar(F),2*F*F-5*F+1+1e-12,c*rho(F)**2-1)])
print("luar<=rho pada (0,f0]:",float((rho(F)-luar(F))[F<=f0].min()))
rng=np.random.default_rng(1)
for f in(1e-6,1e-4,.003,.01,.03,.06,.09,f0,.12,.16,.2,f1):
    m=0
    for _ in range(6):
        X=titik(f,14,rng); s=np.sort(np.r_[rng.random((150,2)),rng.random((250,2))*10**rng.uniform(np.log10(f)-1,0,(250,1))],1); X=np.r_[X,s]
        L=(1-f-q(f))*X[:,0]+q(f)*X[:,1]+f; T=tabel(f,X,X); m=max(m,(T*L[None]/L[:,None]).max())
    print(f"f={f:.6f} wakil terburuk {m:.6f}  rho(f)={rho(f):.6f}  batas bukti {max(rho(f),luar(f)):.6f}")
med=lambda *v:sorted(v)[1]
def F1(a,b,c,d): return med((b+c)/2,min((1-f)*b+f*d,(a+d)/2),max((1-f)*c+f*a,(a+d)/2))
def F2(a,b,c,d): return med((a+d)/2,max(c,(1-f)*a+f*d),min(b,(1-f)*d+f*a))
for f in(.001,.05,.09):
    cs=(.5-f)/(1-f)
    assert np.allclose([F1(0,0,0,1),F1(0,0,2*f,1),F1(0,cs,cs,1),F2(0,0,0,1),F2(0,f,f,1),F2(0,0,.5,1)],[f,f,.5,f,f,.5])
    for G in(F1,F2):
        for _ in range(3000):
            x=np.sort(rng.random(4)); y=np.sort(x+rng.random(4)*rng.integers(0,2,4)*.3); y=np.maximum(x,y)
            assert G(*y)>=G(*x)-1e-12 and abs(G(*(x*2+.7))-2*G(*x)-.7)<1e-12 and abs(G(*(2-x[::-1]))-2+G(*x))<1e-12
print("contoh F1 dan F2: nilai, monoton, homogen, bergeser, setangkup cocok")
# Teorema 16: sup kappa2 dapat negatif (rata-rata aritmetika)
r=5-2*2**.5; g=np.linspace(0,1,401); b,c=np.meshgrid(g,g); K=(b<=c)&(b+c<=1); b,c=b[K],c[K]
N=(1+g[None])/4+b[:,None]-r*(1+b+c)[:,None]/4; D=g[None]-(c-b)[:,None]
print("Teorema 16, F rata-rata aritmetika: sup kappa2 =",float((N[D>1e-9]/D[D>1e-9]).max()))
