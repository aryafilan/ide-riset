"""L-002, Proposisi 11: pada lintasan dengan m sisi dan k=n-1 (beta_k=1), heuristik dua sisi memakai m kueri, OPT=1."""
from algoritma_ikatan import state, opt, beta_k, run
for m in range(2, 13):
    n = m + 1; k = n - 1; E = [(i, i + 1) for i in range(m)]
    iv = [(0, 10)] + [(1 + i * 1e-3, 3 + i * 1e-3) for i in range(1, m)]; w = [.5] + [2.9 - i * 1e-3 for i in range(1, m)]
    lo = [x[0] for x in iv]; up = [x[1] for x in iv]; q = 0
    while (st := state(n, E, lo, up, k)) is not None:
        for i in [i for i in {st[4], st[5]} if lo[i] < up[i]] or [i for i in range(m) if lo[i] <= st[0] <= up[i] and lo[i] < up[i]][:1]:
            lo[i] = up[i] = w[i]; q += 1
    r = opt(n, E, [x[0] for x in iv], [x[1] for x in iv], w, k)[0]
    t = sum(len(B) + (f is not None) for _, _, B, f in run(n, E, iv, k, lambda i, *_: w[i])[0])
    print("m", m, "beta_k", beta_k(n, E, k) if n < 9 else "-", "dua sisi", q, "OPT", r, "Teorema 7", t); assert q == m and r == 1 and t <= 2
