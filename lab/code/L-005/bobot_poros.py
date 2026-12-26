"""Nilai permainan bobot poros (Q.1 pada L-005).

Untuk matriks antisimetris c dengan |c|<=1, cari p (distribusi atas poros) yang meminimumkan
K(c) = max_i [ n p_i (1+|s_i|) + |sum_j p_j c_ij| ],  s_i = rerata c_i.
Batas atas algoritma poros berpemotongan adalah 2(1+K)/delta + O(1).
Pendakian acak mencari c dengan K terbesar. Pakai: python3 bobot_poros.py [benih]
"""
import sys
import numpy as np
from scipy.optimize import linprog


def nilai(c):
    n = len(c)
    s = np.abs(c.sum(1)) / n
    A, b = [], []
    for g in (1, -1):
        M = g * c + np.diag(n * (1 + s))
        A.append(np.hstack([M, -np.ones((n, 1))]))
        b.append(np.zeros(n))
    r = linprog(np.r_[np.zeros(n), 1], np.vstack(A), np.concatenate(b),
                np.r_[np.ones(n), 0][None], [1], bounds=[(0, None)] * n + [(None, None)])
    return r.fun


def daki(n, rng, langkah, kisi):
    c = np.triu(rng.choice(kisi, (n, n)), 1); c = c - c.T
    v = nilai(c)
    for _ in range(langkah):
        d = c.copy()
        for _ in range(rng.integers(1, 4)):
            i, j = rng.choice(n, 2, replace=False)
            x = rng.choice(kisi); d[i, j], d[j, i] = x, -x
        u = nilai(d)
        if u >= v - 1e-12:
            c, v = d, u
    return v, c


if __name__ == "__main__":
    rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
    for n in (2, 10, 40, 100):
        h = n // 2; c = np.zeros((n, n)); c[:h, h:] = 1; c[h:, :h] = -1
        t = np.triu(np.ones((n, n)), 1); t = t - t.T
        print("n", n, "dua kelompok %.4f" % nilai(c), "transitif %.4f" % nilai(t))
    for n in (3, 4, 5, 6, 8, 10):
        for kisi in ([-1, 1], [-1, 0, 1], np.linspace(-1, 1, 9)):
            w = max((daki(n, rng, 600, kisi) for _ in range(4)), key=lambda z: z[0])
            print("n", n, "kisi", len(kisi), "K terbesar %.5f" % w[0], "skor", np.round(np.sort(w[1].sum(1)), 2))
