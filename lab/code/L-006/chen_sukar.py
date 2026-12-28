"""Uji Teorema 14: umpan pada fuzzy TOPSIS baku (normalisasi nilai terbesar, ideal (1,1,1) dan (0,0,0),
jarak titik dijumlahkan per kriteria, semua bobot 1). Reduksi himpunan bebas; hanya satu alternatif yang fuzzy.
Skor dihitung dari definisi dengan mpmath, tanpa memakai penyederhanaan pada bukti."""
import sys
from itertools import combinations
import networkx as nx, numpy as np
from mpmath import mp, mpf, sqrt
from scipy.optimize import minimize
mp.dps = 40
R3 = sqrt(mpf(3))
e = lambda s: s/R3+sqrt(1-2*s/3+s*s/3)-1


def bangun(G, k):
    n = G.number_of_nodes(); n1 = n+1; S = mpf(n+k)/2; A = mpf(1)/2; g = mpf(1)/10
    et = mpf(1)/1000; e2 = mpf(1)/(1000*n1)
    E = n*e(mpf(1)/2)+k*(e(mpf(1))-e(mpf(1)/2))
    x0 = (n1*S/R3-A*E+1.5*et)/(S*(E+n1)); q = 10**6*n1**2
    x = mpf(int(mp.nint(x0*q)))/q                                      # rasional, penyebut polinomial
    psi = (A+x*S)*E-n1*(1/R3-x)*S; assert et <= psi <= 2*et, psi
    teg = lambda b, v: [(b,)*3]+[(t,)*3 for t in v]
    alt = [teg(A, [x]*n), [(A,)*3]+[(mpf(0), mpf(0), mpf(1))]*n, teg(mpf(1), [mpf(0)]*n)]   # p, F, pengisi maksimum
    for v in range(n):
        alt.append(teg(A+g*(mpf(1)/2-e2), [x-g if u == v else x for u in range(n)]))        # t_v > 1/2-e2
        alt.append(teg(A-g*(1+e2), [x+g if u == v else x for u in range(n)]))               # t_v < 1+e2
    for a, b in G.edges: alt.append(teg(A-g*(mpf(3)/2+e2), [x+g if u in (a, b) else x for u in range(n)]))
    alt.append(teg(A+g/n*(S-e2), [x-g/n]*n)); alt.append(teg(A-g/n*(S+e2), [x+g/n]*n))
    assert all(0 <= c <= 1 for a in alt for t in a for c in t)
    return alt


def skor(alt, s):
    r = []
    for a in alt:
        N = sum(sqrt(sum((sj*c)**2 for c in t)/3) for sj, t in zip(s, a))
        M = sum(sqrt(sum((1-sj*c)**2 for c in t)/3) for sj, t in zip(s, a)); r.append(N/(N+M))
    return r


def sela(alt, s):
    r = skor(alt, s); return r[0]-max(r[1:])


def cari(alt, rng, mulai):
    X = np.array([[[float(c) for c in t] for t in a] for a in alt]); d = X.shape[1]
    def f(s):
        Y = X*s[None, :, None]; N = np.sqrt((Y**2).mean(2)).sum(1); M = np.sqrt(((1-Y)**2).mean(2)).sum(1)
        c = N/(N+M); return c[0]-c[1:]
    best = -1
    for _ in range(mulai):
        s0 = np.r_[rng.choice([1, rng.uniform(.3, 1)]), rng.choice([.5, .75, 1], d-1)]*rng.uniform(.95, 1, d)
        z = np.r_[s0, f(s0).min()]
        r = minimize(lambda z: -1e3*z[-1], z, jac=lambda z: np.r_[np.zeros(d), -1e3], method='SLSQP',
                     bounds=[(.05, 1)]*d+[(None, None)], constraints={'type': 'ineq', 'fun': lambda z: 1e3*(f(z[:-1])-z[-1])},
                     options=dict(maxiter=200, ftol=1e-10))
        s = np.clip(r.x[:-1], .05, 1); best = max(best, f(s).min())
    return best


if __name__ == '__main__':
    rng = np.random.default_rng(1); ya = tidak = 0; my = 1; mt = -1; langgar = 0
    for G in nx.graph_atlas_g():
        n = G.number_of_nodes()
        if n not in (5, 6) or (n == 6 and G.number_of_edges() % 3): continue
        for k in range(1, n+1):
            I = next((c for c in combinations(range(n), k) if not any(G.has_edge(a, b) for a, b in combinations(c, 2))), None)
            alt = bangun(G, k)
            if I is not None:
                m = sela(alt, [mpf(1)]+[mpf(1) if v in I else mpf(1)/2 for v in range(n)]); ya += 1; my = min(my, m); langgar += m <= 0
            elif k <= max(len(c) for c in nx.find_cliques(nx.complement(G)))+1:
                m = cari(alt, rng, 12); tidak += 1; mt = max(mt, m); langgar += m > 0
    print('ya', ya, 'sela terkecil', mp.nstr(my, 5), '| tidak', tidak, 'sela terbaik', '%.3e' % mt, '| pelanggaran', langgar)
