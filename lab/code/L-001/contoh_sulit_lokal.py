# Uji mandiri Teorema 6 dan 10: SLSQP pada "dapatkah A menjadi yang terbaik" untuk graf acak kecil.
# Pertanyaan: apakah solver lokal gagal menemukan bobot saksi pada graf yang memiliki himpunan bebas berukuran k?
import itertools, numpy as np
from scipy.optimize import minimize
rng = np.random.default_rng(3)
def celah(n, k, E):  # memaksimalkan t dengan syarat C_A - C_l >= t; peubah p=w/alfa
    al = 1/(2*k); w = lambda p: p*al
    F = [lambda p: k-(p*p).sum()]+[lambda p, i=i, j=j: p[i]**2+p[j]**2-1 for i, j in E]
    # A terbaik tepat ketika semua A_l-B_l <= 0
    def coba(p0):
        s = minimize(lambda z: z[-1], np.r_[p0, 1.], method="SLSQP", bounds=[(0,1)]*n+[(-1,k)],
            constraints=[dict(type="eq", fun=lambda z: z[:-1].sum()-k)]+[dict(type="ineq", fun=lambda z, f=f: z[-1]-f(z[:-1])) for f in F], options=dict(maxiter=300))
        return max(f(s.x[:-1]) for f in F) if abs(s.x[:-1].sum()-k) < 1e-6 else 9
    return coba
for n, k in ((8,3),(12,4),(16,5)):
    ya = g1 = g10 = 0
    while ya < 40:
        E = [e for e in itertools.combinations(range(n), 2) if rng.random() < .5]; S = set(E)
        if not any(not any(e in S for e in itertools.combinations(I, 2)) for I in itertools.combinations(range(n), k)): continue
        ya += 1; c = celah(n, k, E); h = []
        for t in range(10):
            p0 = rng.random(n); p0 = np.clip(p0*k/p0.sum(), 0, 1); h.append(c(p0) < 1/20)  # 1/10 = celah Teorema 10
        g1 += not h[0]; g10 += not any(h)
    print(f"n={n} k={k}: {ya} graf berjawaban ya; SLSQP gagal {g1} (1 awal), {g10} (10 awal)", flush=True)
