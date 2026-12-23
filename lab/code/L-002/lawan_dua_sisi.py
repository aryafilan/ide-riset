"""L-002: apakah heuristik 'dua sisi' (hanya mengueri sisi penentu a dan b) juga memenuhi batas (beta_k+1)*OPT?
Mencari pelanggaran pada instance kecil dengan lawan acak. Argumen: benih detik nmaks Umaks"""
import random, sys, time
from algoritma_ikatan import state, opt, beta_k
from struktur_partisi import comps
seed, sec, N, UM = int(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
random.seed(seed); t0 = time.time(); nt = bad = 0; big = {}; ex = {}
while time.time() - t0 < sec:
    n = random.randint(3, N); m = random.randint(n - 1, UM)
    E = [tuple(random.sample(range(n), 2)) for _ in range(m)]
    if len(set(comps(n, E))) > 1: continue
    k = random.randint(2, n - 1); D = random.choice([3, 4]); iv = []
    for i in range(m):
        x, y = sorted(random.sample(range(D + 1), 2)) if random.random() < .9 else [random.randint(0, D)] * 2
        iv.append((x + 1e-3 + i * 1e-6, y - 1e-3 - i * 1e-6) if x < y else (x + i * 1e-6,) * 2)
    lo = [x[0] for x in iv]; up = [x[1] for x in iv]; q = 0
    br = random.random(); z = random.uniform(0, D)
    def ans(i):
        l, u = iv[i]
        if random.random() < br: return l + (u - l) * random.choice([1e-4, 1 - 1e-4]) * random.uniform(.99, 1)
        return min(u - 1e-5, max(l + 1e-5, z + random.uniform(-.3, .3))) + random.uniform(-1e-7, 1e-7)
    while True:
        st = state(n, E, lo, up, k)
        if st is None: break
        S = [i for i in {st[4], st[5]} if lo[i] < up[i]] or [i for i in range(m) if lo[i] <= st[0] <= up[i] and lo[i] < up[i]][:1]
        for i in S: lo[i] = up[i] = ans(i); q += 1
    if not q: continue
    nt += 1; w = [lo[i] if lo[i] == up[i] else ans(i) for i in range(m)]
    r = opt(n, E, [x[0] for x in iv], [x[1] for x in iv], w, k)[0]
    if q / r > big.get(0, 0) or q > 2 * r:
        b = beta_k(n, E, k)
        if q / r > big.get(b, 0): big[b] = q / r; ex[b] = (n, k, E, [(round(x), round(y)) for x, y in iv], [round(x, 2) for x in w], q, r)
        bad += q > (b + 1) * r
print("tak trivial", nt, "melebihi (beta_k+1)*OPT:", bad, {b: round(v, 2) for b, v in sorted(big.items())})
for b, v in sorted(ex.items()):
    if v[5] > (b + 1) * v[6]: print("beta_k", b, v)
