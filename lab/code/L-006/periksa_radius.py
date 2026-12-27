"""Uji mandiri batas bawah radius_umpan.py: kisi rapat s (n=3) dan contoh acak (n=5)."""
import numpy as np
from radius_umpan import radius, acak
rng = np.random.default_rng(11); langgar = 0; uji = 0; rapat = []
for ulang in range(40):
    n = 3 if ulang % 2 else 5; m = int(rng.integers(3, 8))
    T = acak(m, n, rng); w = rng.dirichlet(np.ones(n)*3); w2 = w*w
    r = ((T**2)*w2).sum(1)/(((1-T)**2)*w2).sum(1); p = np.argsort(r)[1]
    lb, ub, _ = radius(T, w, p)
    top = lb if np.isfinite(lb) else 1e4
    s0 = 1/(1+top*1.0)
    if n == 3:
        g = np.linspace(s0, 1, 61); S = np.stack(np.meshgrid(g, g, g), -1).reshape(-1, 3)
    else:
        S = s0+(1-s0)*rng.random((200000, n)); k = rng.random(S.shape); S[k < .25] = s0; S[k > .75] = 1
    N = np.zeros((len(S), m)); M = N.copy()
    for j in range(n):
        N += w2[j]*(1-S[:, [j]]*T[:, j])**2; M += w2[j]*(S[:, [j]]*T[:, j])**2
    R = M/N; menang = R[:, p] < np.delete(R, p, 1).min(1)-1e-12
    uji += len(S); langgar += int(menang.sum())
    if np.isfinite(ub): rapat.append((ub-lb)/ub)
print('titik s di bawah batas bawah:', uji, '| menang (harus 0):', langgar, '| celah median', np.median(rapat), 'maks', max(rapat))
