# Uji pada data terbit: Tabel 1 Gaona, Guisasola, dan Baeza (2025), 4 alternatif dan 10 kriteria.
# https://www.sciencedirect.com/science/article/pii/S2772662225000980 (disalin dari halaman, perlu dicocokkan dengan PDF)
# Bobot w_j pada [(1-r)/10,(1+r)/10], jumlah 1. Kompilasi: gcc -O2 -shared -fPIC -DSKALA -Dmain=main_asli -o LIB pembungkus.c -lm
import ctypes, sys, itertools
import numpy as np
from scipy.optimize import minimize
lib = ctypes.CDLL(sys.argv[1]); lib.simpul.restype = ctypes.c_long
D = ctypes.POINTER(ctypes.c_double); p = lambda a: a.ctypes.data_as(D)
X = np.array([[152,2.7,86.2,76.7,77.1,63.4,33.1,7.7,1.8,9.9],[164.6,2.7,86.1,77,82.3,63.8,32.9,4.2,1.6,9.9],
              [194.6,12.7,85.9,50.5,70.5,86,49,6.4,1.4,18.1],[269.4,3.2,85.8,72,86.5,87.3,35.6,4.2,1.3,10.9]])
manfaat = np.array([0,0,1,1,1,0,0,0,0,0], bool); nama = ["A2/O-S","A2/O-D","BARD","UCT"]; n = 10
lo, hi = X.min(0), X.max(0); Z = (X-lo)/(hi-lo); Z[:, ~manfaat] = 1-Z[:, ~manfaat]
wv = (ctypes.c_double*41).in_dll(lib, "wv_salin")
def C(x, w, s): a = np.sqrt(((s*w*x)**2).sum()); b = np.sqrt(((s*w*(1-x))**2).sum()); return a/(a+b)
for norma, s in (("min-maks", np.ones(n)), ("vektor", (hi-lo)/np.sqrt((X**2).sum(0)))):
    lib.skala(n, p(s)); w0 = np.full(n, .1); c = [C(z, w0, s) for z in Z]
    print(f"\nNormalisasi {norma}; kedekatan pada bobot sama:", dict(zip(nama, np.round(c, 4).tolist())))
    urut = np.argsort(c)[::-1]
    for i, k in itertools.combinations(urut, 2):
        out = []
        for r in (.1,.2,.3,.5,.7,.9,1.):
            l = np.full(n, max(0,(1-r)/n)); h = np.full(n, (1+r)/n)
            res = lib.putus(n, p(Z[k].copy()), p(Z[i].copy()), p(l), p(h)); nd = lib.simpul()
            mc = lib.sampel(100000)
            f = lambda w: C(Z[i], w, s)-C(Z[k], w, s)
            q = minimize(f, w0, method="SLSQP", bounds=[(max(a,1e-9), b) for a, b in zip(l, h)], constraints=dict(type="eq", fun=lambda w: w.sum()-1), options=dict(maxiter=500, ftol=1e-13))
            if res == 1:
                w = np.array(wv[:n]); assert abs(w.sum()-1) < 1e-8 and f(w) < 0
            out.append(f"r={r}:{ {1:'langgar',0:'sertifikat',-1:'batas'}[res]}/{nd}/mc{'+' if mc else '-'}/lokal{'+' if q.fun < -5e-4 else '-'}")
        print(f"  {nama[i]} > {nama[k]}: " + "  ".join(out))
