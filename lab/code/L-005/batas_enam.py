"""Uji ketaksamaan bukti Proposisi 8 pada L-005 (batas atas 6/delta + 5).

Bukti berlaku untuk bobot acuan w sembarang (tidak harus optimum), jadi w dan B dibuat langsung.
e_ij = a_ij - (w_j - w_i), B = {|e|>1}, c = e dipotong ke [-1,1], sigma = tanda e pada B.
Diperiksa: (1) batas kelebihan per pasangan, (2) keberadaan bobot poros x,
(3) rerata berbobot V <= 6|B| dan R <= 5|B|, (4) nilai program linear untuk poros terpilih.
Pakai: python3 batas_enam.py [benih] [banyak percobaan]
"""
import sys
import numpy as np
from scipy.optimize import linprog

EPS = 1e-9


def bobot(c):
    """x>=0 berjumlah n yang meminimumkan max_i x_i + |rerata_j c_ij (x_i+x_j)|."""
    n = len(c)
    s = c.sum(1) / n
    I = np.eye(n)
    M = c / n + np.diag(s)
    A = np.vstack([np.hstack([I + g * M, -np.ones((n, 1))]) for g in (1, -1)])
    r = linprog(np.r_[np.zeros(n), 1], A, np.zeros(2 * n), np.r_[np.ones(n), 0][None], [n],
                bounds=[(0, None)] * n + [(None, None)])
    return r.x[:n], r.fun


def buat(n, rng):
    """Galat e antisimetris; beberapa ragam, termasuk yang menekan batas."""
    ragam = rng.integers(5)
    e = rng.uniform(-1, 1, (n, n))
    if ragam in (1, 3):
        u = rng.permutation(n); e = np.sign(u[None] - u[:, None]) * 1.0      # transitif
    if ragam in (2, 4):
        g = rng.random(n) < .5; e = g[:, None] * 1.0 - g[None] * 1.0          # dua kelompok
    m = rng.random((n, n)) < rng.choice([.03, .1, .3])
    if ragam >= 3:                                                             # galat searah dengan e
        e = np.where(m, np.where(e == 0, 1, np.sign(e)) * rng.choice([2., 3., 4., 5.], (n, n)), e)
    else:
        e = np.where(m, rng.choice([-1, 1], (n, n)) * rng.uniform(1.01, 6, (n, n)), e)
    e = np.triu(e, 1)
    return e - e.T


def periksa(e, lp=False):
    n = len(e)
    B = np.abs(e) > 1 + EPS
    opt = B.sum() // 2
    c = np.clip(e, -1, 1); sg = np.where(B, np.sign(e), 0)
    V = np.zeros(n); R = np.zeros(n)
    for i in range(n):
        D = e + e[i][:, None] - e[i][None, :]          # D_jk = a_ij + a_jk - a_ik
        E = D + c[i][None, :] - c[i][:, None]          # galat w' (potongan)
        buang = np.abs(D) > 3 + EPS
        y = np.where(buang, 0, np.maximum(np.abs(E) - 1, 0))
        lain = np.arange(n) != i
        for j in range(n):
            for k in range(j + 1, n):
                if j == i or k == i:
                    assert y[j, k] < 1e-7 and not buang[j, k]; continue
                bt = 0
                if B[j, k]:
                    bt = 2 + sg[j, k] * (c[i, k] - c[i, j])
                if B[i, j]:
                    bt = bt + 1 + sg[i, j] * c[i, k]
                if B[i, k]:
                    bt = bt + 1 + sg[i, k] * c[i, j]
                assert y[j, k] <= bt + 1e-7, (i, j, k, y[j, k], bt)
                if buang[j, k]:
                    assert B[j, k] or B[i, j] or B[i, k]
        V[i] = y[np.ix_(lain, lain)].sum() / 2; R[i] = buang.sum() / 2
    x, K = bobot(c)
    assert K <= 2 + 1e-7, K
    p = x / n
    assert p @ V <= 6 * opt + 1e-6 and p @ R <= 5 * opt + 1e-6
    return (p @ V / opt, p @ R / opt, K) if opt else (0, 0, K)


if __name__ == "__main__":
    rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
    N = int(sys.argv[2]) if len(sys.argv) > 2 else 1500
    h = np.array([periksa(buat(int(rng.integers(4, 15)), rng)) for _ in range(N)])
    print(N, "instance lolos; maksimum V/|B|, R/|B|, K:", h.max(0).round(4))
    K = [bobot(buat(int(n), rng).clip(-1, 1))[1] for n in rng.integers(20, 80, 300)]
    print("n 20-79: K terbesar", round(max(K), 5))
