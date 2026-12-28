"""Uji Proposisi 13 (Q.10): model Teorema 12, r=3. Kemenangan pada rentang (l,u) dapat diwujudkan umpan yang
semuanya kalah dari p tepat bila c_p > w_j^2/(rW-w_j^2) untuk setiap kriteria yang atapnya naik.
Mencari contoh satu kriteria: p menang hanya bila umpannya mengungguli p."""
import numpy as np
rng = np.random.default_rng(3); lo = np.r_[0, 10**np.linspace(-2, 4, 200)]; L, U = np.meshgrid(lo, lo, indexing='ij')
hanya = tot = 0; contoh = None
for _ in range(4000):
    m = rng.integers(2, 5); X = np.sort(rng.integers(0, 13, (m, 3)), 1); M, mi = X.max(), X.min()
    if M == mi: continue
    l, u = mi-L*(M-mi), M+U*(M-mi)
    c = np.array([((x[:, None, None]-l)**2).sum(0)/np.maximum(((u-x[:, None, None])**2).sum(0), 1e-12) for x in X])
    for p in range(m):
        win = c[p] > np.delete(c, p, 0).max(0)*(1+1e-9)
        if not win.any(): continue
        tot += 1; ok = win & ((U == 0) | (c[p] > .5))
        if not ok.any():
            hanya += 1
            if contoh is None or m < len(contoh[0]): contoh = (X.tolist(), p, float(c[p][win].max()))
print('dapat dimenangkan', tot, '| hanya dengan umpan yang mengungguli p', hanya, '| contoh', contoh)
