"""L-002: cari contoh penyangkal rasio <= max(2, beta), beta dihitung pada multigraf penuh.
Argumen: benih, detik, banyak sisi tak pasti, beta target."""
import random, sys, time
from permainan_kueri import *
seed, sec, U, B = map(int, sys.argv[1:5]); random.seed(seed)
t0 = time.time(); cnt = 0; best = (F(0),); hist = {}
while time.time() - t0 < sec:
    n = random.randint(3, 5)
    E = [tuple(sorted(random.sample(range(n), 2))) for _ in range(random.randint(max(n - 1, U), U + 1))]
    if len(set(comps(n, E))) > 1 or bond(n, E) != B: continue
    unc = set(random.sample(range(len(E)), U)); iv = []
    for i in range(len(E)):
        if i in unc: iv.append(random.choice([(0, 2), (1, 3), (0, 3), (1, 2), (0, 1), (2, 3)][:4]))
        else: a = random.randint(0, 3); iv.append((a, a))
    for k in range(2, n):
        r = ratio(n, E, iv, k); cnt += 1; hist[r] = hist.get(r, 0) + 1
        if r > best[0]: best = (r, n, E, iv, k)
print("U", U, "beta", B, "kasus", cnt, "maks", best[0], best[1:], "PENYANGKAL" if best[0] > max(2, B) else "", flush=True)
