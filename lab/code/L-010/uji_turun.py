"""Apakah daerah layak cembung untuk bobot OWA turun? Cari titik tengah tak layak secara sistematis."""
import numpy as np, itertools
def feas(x,w,eps):
    y=np.sort(x)[::-1]; g=w@y
    return y[0]-g<=eps+1e-12 and g-y[-1]<=eps+1e-12
w=np.array([.6,.3,.1]); eps=0.1
grid=np.linspace(0,0.5,26); pts=[np.array(p) for p in itertools.product(grid,repeat=3) if feas(np.array(p),w,eps)]
print(len(pts))
for a in pts:
    for b in pts:
        if not feas((a+b)/2,w,eps):
            ya=np.sort(a)[::-1]; print("a",a,"b",b,"tengah",(a+b)/2, "g_a",w@ya); raise SystemExit
print("tidak ditemukan")
