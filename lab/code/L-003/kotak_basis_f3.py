"""L-003, sesi 2026-12-24 20.32 WIB: seberapa besar kotak di sekitar titik kritis tempat penyelesaian
basis x(c) (dari basis_simbolik_f3.py) tetap layak primal. Numerik saja, sebagai bahan bukti f_3=alpha_3.
Koordinat: c=(1,c1,c2). Jalankan dari folder ini."""
import sys;sys.path.insert(0,'.')
exec(open('basis_simbolik_f3.py').read().split("Fs=sp.factor")[0])
import numpy as np
s=sol[0];keys=[k for k in nz]
fx=[sp.lambdify((c1,c2),s.get(V[k],V[k]),'numpy') for k in keys]
def layak_di(a,b2):
    xv=np.zeros(tot+1)
    for k,f in zip(keys,fx): xv[k]=float(f(a,b2))
    if xv.min()<-1e-12: return False
    if (Ad@xv-b).max()>1e-12: return False
    cc=[1,a,b2]
    for S in range(n):
        if sum(cc[j]*xv[j*n+S] for j in range(m))>xv[tot]*sum(cc[j] for j in range(m) if S>>j&1)+1e-12: return False
    return True
a0,b0=cn[1],cn[2]
for r in [0.02,0.05,0.1,0.2,0.3,0.5]:
    g=np.linspace(-r,r,11);ok=all(layak_di(a0*(1+u),b0*(1+v)) for u in g for v in g)
    print('simpangan relatif',r,'semua layak' if ok else 'ada yang tak layak')
