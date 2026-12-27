"""L-005, Proposisi 10: instance acak dengan w=0 bernilai LP kecil tetapi setiap w melanggar >= (alpha-o(1)) LP/delta.
Satuan delta. Pasangan berarah acak j->k dengan kelebihan s~nu; dilanggar bila x_k-x_j < s-1 (sisi lain diabaikan, jadi batas bawah).
Bobot nu dari pengali LP pada hukum terbaik, ditambah massa pada s=0. Pencarian lokal hanya memberi batas ATAS bagi minimum sebenarnya.
"""
import json, numpy as np
from scipy.optimize import linprog
from pembulatan_acak import BERKAS, T_ac
z = json.load(open(BERKAS)); p = np.array(z)/sum(z); N = len(p); M = 4
B = np.array([T_ac(e, M) for e in np.eye(N)]); u = np.linspace(0, 1, N*M+1)
T = np.correlate(p, p, "full")[N-1:]@B; J = np.zeros((N, N))
for k in range(N): J[k, :N-k] += p[k:]; J[k, k:] += p[:N-k]
G = B.T@J
s = linprog(np.r_[np.zeros(N), 1], np.r_[np.c_[G[:-1], -(1-u[:-1])], np.c_[-G, -(1+u)]], np.r_[-T[:-1], T-1],
            np.r_[np.ones(N), 0][None], [0], bounds=[(max(-1e-4, -x), 1e-4) for x in p]+[(0, None)])
m = -s.ineqlin.marginals; S = np.r_[1-u[:-1], 1+u]; ok = m > 1e-9; S, m = S[ok], m[ok]
print("alpha hukum %.5f; %d nilai s" % (s.fun, len(S)))
for berat0 in (1, 4):
    SS = np.r_[0, S]; nu = np.r_[berat0*m.sum(), m]; nu = nu/nu.sum()
    for n in (100, 300, 600):
        rng = np.random.default_rng(n); s_ = rng.choice(SS, (n, n), p=nu); O = np.triu(rng.random((n, n)) < .5, 1)
        # C[j,k]: arah j->k; s pada pasangan
        s_ = np.triu(s_, 1); s_ = s_+s_.T; D = O | (~O & ~np.eye(n, dtype=bool)).T & np.tril(np.ones((n, n), bool), -1)
        D = O.copy(); il = np.tril_indices(n, -1); D[il] = ~O.T[il]
        L = np.triu(s_, 1).sum(); best = 1e18
        for t in range(4):
            x = [np.zeros(n), rng.choice(N, n, p=p)/N+rng.random(n)/N, rng.random(n), rng.random(n)*3][t]
            while True:
                ub = False
                for j in rng.permutation(n):
                    lo = x+np.where(D[:, j], s_[:, j]-1, -1e9)          # perlu x_j >= x_i+s-1
                    hi = x-np.where(D[j], s_[j]-1, -1e9)                 # perlu x_j <= x_k-(s-1)
                    q = np.delete(np.arange(n), j); a = np.sort(lo[q]); b = np.sort(hi[q])
                    kand = np.r_[x[j], a[a > -1e8], b[b < 1e8]]
                    c = (n-1-np.searchsorted(a, kand+1e-9, "right"))+np.searchsorted(b, kand-1e-9, "left")
                    i = c.argmin()
                    if c[i] < c[0]: x[j] = kand[i]; ub = True
                if not ub: break
            v = sum(((x[None]-x[:, None]) < s_-1-1e-9)[D].sum() for _ in [0]); best = min(best, v)
        print("massa s=0: %d kali, n=%d: pelanggaran/LP = %.4f" % (berat0, n, best/L))
