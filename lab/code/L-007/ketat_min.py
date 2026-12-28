"""L-007 Proposisi 4: T=min, satu pasangan salah (j,k), OPT=1. Titik i berkemiripan a_i dengan j dan k; antartitik min(a_i,a_i').
Tingkat ke-q (q=1..h) berisi g^(h-q) titik. Rerata biaya PIVOT dari simulasi."""
import numpy as np
rng = np.random.default_rng(1)
def buat(h, g):
    a = np.concatenate([[q]*g**(h-q) for q in range(1, h+1)]); n = len(a)+2; b = np.r_[h, h, a]
    R = np.minimum.outer(b, b); np.fill_diagonal(R, h); R[0, 1] = R[1, 0] = 0; return R
def pivot(R, h):
    R = R.copy(); hid = rng.permutation(len(R)); tot = 0
    for t, i in enumerate(hid[:-2]):
        r = hid[t+1:]; v = R[i, r]; lo = np.minimum.outer(v, v); hi = np.where(v[:, None] == v[None, :], h, lo)
        X = R[np.ix_(r, r)]; Y = np.clip(X, lo, hi); np.fill_diagonal(Y, h); tot += (Y != X).sum()/2; R[np.ix_(r, r)] = Y
    return tot
for g in (3,):
    for h in range(1, 7):
        R = buat(h, g); x = [pivot(R, h) for _ in range(3000 if h < 6 else 600)]
        print(f'h={h} n={len(R)} rerata biaya/OPT = {np.mean(x):.2f} +- {np.std(x)/len(x)**.5:.2f} | batas 3*min(h,H_n-1.5) = {3*min(h, sum(1/i for i in range(1, len(R)+1))-1.5):.2f}', flush=True)
