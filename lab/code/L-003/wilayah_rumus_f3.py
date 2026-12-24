"""L-003, sesi 2026-12-24 20.32 WIB: wilayah tempat rumus rasional Phi_3 sama dengan LP. Jalankan dari folder ini."""
import numpy as np,sys
sys.path.insert(0,'.')
import tipe_pecahan_ringkas as T
P=T.bangun(3)
def R(c):
    a,b,d=c
    num=(a+b+d)**2*(2*a*b+a*d+b*b+b*d)
    den=2*a**3*b+a**3*d+4*a*a*b*b+5*a*a*b*d+a*a*d*d+3*a*b**3+5*a*b*b*d+4*a*b*d*d+a*d**3+b**4+2*b**3*d+2*b*b*d*d+b*d**3
    return num/den
c0=np.array([0.2228,0.3776,0.3996]);rng=np.random.default_rng(1)
for r in [0.01,0.03,0.06,0.1,0.2]:
    ok=0;N=200
    for _ in range(N):
        c=np.abs(c0+rng.normal(0,r,3));F=T.nilai(c,P)[0]
        ok+=abs(F-R(c))<1e-9
    print(r,ok/N)
