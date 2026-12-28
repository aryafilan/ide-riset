"""Uji Proposisi 15: fuzzy TOPSIS baku, semua lawan tegas dan p fuzzy. Untuk ambang th tetap syaratnya cembung.
Membandingkan sela terbaik dari kisi th + SLSQP cembung dengan pencarian acak s."""
import numpy as np
from scipy.optimize import minimize
rng = np.random.default_rng(5); buruk = 0; selisih = []
for _ in range(60):
    m, n = rng.integers(3, 6), rng.integers(2, 4)
    P = np.sort(rng.random((n, 3)), 1); Y = rng.random((m, n)); M = np.maximum(Y.max(0), P.max(1)); P /= M[:, None]; Y /= M
    h = lambda s: np.sqrt(((1-s[:, None]*P)**2).mean(1)).sum(); nu = np.sqrt((P**2).mean(1))
    sela = lambda s: s@nu/(s@nu+h(s))-(Y@s).max()/n
    best = -1
    for th in np.linspace(.01, .99, 99):          # maks g: N_p-th(N_p+M_p)>=g, th*n-N_i>=g (cembung)
        c = lambda z: np.r_[(1-th)*(z[:-1]@nu)-th*h(z[:-1])-z[-1], th*n-Y@z[:-1]-z[-1]]
        r = minimize(lambda z: -z[-1], np.r_[np.full(n, .5), -n], method='SLSQP', bounds=[(.1, 1)]*n+[(None, None)], constraints={'type': 'ineq', 'fun': c})
        if r.success: best = max(best, sela(np.clip(r.x[:-1], .1, 1)))
    S = rng.uniform(.1, 1, (20000, n)); a = max(sela(s) for s in S); selisih.append(a-best); buruk += a > .01 and best <= 0
print('data 60 | sela acak > 0.01 tetapi kisi gagal:', buruk, '| (acak - kisi) terbesar', round(max(selisih), 5))
