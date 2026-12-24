"""L-003, sesi 2026-12-24 20.32 WIB: sampel acak nilai LP Phi_3. Jalankan dari folder ini."""
import numpy as np,sys
sys.path.insert(0,'.')
import tipe_pecahan_ringkas as T
T.METODE='highs-ds'
P=T.bangun(3);rng=np.random.default_rng(7);mx=0;arg=None
for i in range(4000):
    c=rng.dirichlet([0.5,0.5,0.5]) if i%2 else rng.dirichlet([3,3,3])
    F=T.nilai(c,P)[0]
    if F>mx: mx,arg=F,c
print(mx,arg)
