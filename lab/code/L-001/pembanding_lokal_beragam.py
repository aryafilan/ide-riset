# Seperti pembanding_lokal.py, tetapi batas bobot beragam: bobot dasar Dirichlet(1), batas dasar*(1-r) sampai dasar*(1+r'),
# r dan r' acak per kriteria sampai rmaks. Titik awal SLSQP: titik tengah layak. i unggul pada titik itu.
# "terlewat besar" menghitung kegagalan dengan selisih saksi > 0.01.
import sys; R0 = sys.argv[2]; sys.argv[2] = "0"
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()): exec(open("pembanding_lokal.py").read())
R = int(R0); rng = np.random.default_rng(99)
wv = (ctypes.c_double*41).in_dll(lib, "wv_salin")
def tengah(l, h): return l + (1-l.sum())/(h.sum()-l.sum())*(h-l)
print(" n rmaks langgar sertif batas | terlewat: MC  SLSQP-1  SLSQP-10 | selisih saksi terbesar yang dilewatkan SLSQP-1")
for n, rm in [(4,1.),(6,1.),(10,1.),(4,3.),(6,3.),(10,3.),(20,3.)]:
    V = S = L = mm = m1 = m10 = 0; big = 0.
    for _ in range(R):
        while True:
            d = rng.dirichlet(np.ones(n)); l = d*(1-np.minimum(1, rm*rng.random(n))); h = np.minimum(1, d*(1+rm*rng.random(n)))
            w = tengah(l, h); xk, xi = rng.random((2, n))
            if C(xk, w) < C(xi, w): break
        res = lib.putus(n, p(xk), p(xi), p(l), p(h)); mc = lib.sampel(100000)
        one = lokal(xk, xi, l, h, w); ten = max([one]+[lokal(xk, xi, l, h, awal(l, h)) for _ in range(9)])
        if res == 1:
            sak = np.array(wv[:n]); g = C(xk, sak)-C(xi, sak); V += 1; mm += not mc
            if one <= 5e-4: m1 += 1; big = max(big, g, ten)
            m10 += ten <= 5e-4
        elif res == 0: S += 1; assert ten <= 1e-3+1e-9
        else: L += 1
    print(f"{n:2d} {rm:.1f} {V:6d} {S:6d} {L:4d}   | {mm:12d} {m1:8d} {m10:9d} | {big:.4f}", flush=True)
