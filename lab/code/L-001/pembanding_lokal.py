# Bandingkan algoritma bersertifikat dengan solver lokal (SLSQP) dan Monte Carlo pada soal yang sama.
# Kompilasi dahulu: gcc -O2 -shared -fPIC -Dmain=main_asli -o LIB pembungkus.c -lm
# Dijalankan: python3 pembanding_lokal.py LIB banyak_pasangan
# Pasangan diurutkan supaya i unggul pada bobot sama; pertanyaannya apakah k dapat unggul.
import ctypes, sys
import numpy as np
from scipy.optimize import minimize
lib = ctypes.CDLL(sys.argv[1]); R = int(sys.argv[2]); D = ctypes.POINTER(ctypes.c_double)
p = lambda a: a.ctypes.data_as(D)
def C(x, w):
    a = np.sqrt(((w*x)**2).sum(-1)); b = np.sqrt(((w*(1-x))**2).sum(-1)); return a/(a+b)
def grad(x, w):
    a = np.sqrt(((w*x)**2).sum()); b = np.sqrt(((w*(1-x))**2).sum())
    return (b*(w*x*x)/a - a*(w*(1-x)**2)/b)/(a+b)**2
rng = np.random.default_rng(2026)
def awal(l, h):  # titik acak layak: arah acak dari pusat, dipotong pada batas, lalu diperbaiki jumlahnya
    w = l + rng.random(len(l))*(h-l)
    for _ in range(50):
        d = 1-w.sum()
        if abs(d) < 1e-14: break
        ruang = (h-w) if d > 0 else (w-l); w = w + d*ruang/ruang.sum()
    return w
def lokal(xk, xi, l, h, w0):
    f = lambda w: C(xi, w)-C(xk, w); g = lambda w: grad(xi, w)-grad(xk, w)
    s = minimize(f, w0, jac=g, method="SLSQP", bounds=list(zip(l, h)), options=dict(maxiter=300, ftol=1e-13),
                 constraints=dict(type="eq", fun=lambda w: w.sum()-1, jac=lambda w: np.ones(len(w))))
    w = np.clip(s.x, l, h); return -f(w) if abs(w.sum()-1) < 1e-8 else -1
print(" n   r  langgar sertif batas | terlewat: MC  SLSQP-1  SLSQP-10 | bantah sertifikat (selisih > 1e-3)")
for n, r in [(4,.2),(6,.2),(10,.2),(20,.2),(6,.5),(10,.5),(20,.5),(6,1.),(10,1.)]:
    V = S = L = mm = m1 = m10 = bad = 0
    l = np.full(n, max(0,(1-r)/n)); h = np.full(n, (1+r)/n)
    for _ in range(R):
        while True:
            xk, xi = rng.random((2, n)); w = np.full(n, 1/n)
            if C(xk, w) < C(xi, w): break
        res = lib.putus(n, p(xk), p(xi), p(l), p(h))
        mc = lib.sampel(100000)
        one = lokal(xk, xi, l, h, w)
        ten = max([one]+[lokal(xk, xi, l, h, awal(l, h)) for _ in range(9)])
        if res == 1: V += 1; mm += not mc; m1 += one <= 5e-4; m10 += ten <= 5e-4
        elif res == 0: S += 1; bad += ten > 1e-3
        else: L += 1
    print(f"{n:2d} {r:.1f} {V:6d} {S:6d} {L:4d}   | {mm:12d} {m1:8d} {m10:9d} | {bad}", flush=True)
