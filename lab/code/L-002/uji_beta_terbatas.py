"""L-002: uji dugaan rasio <= max(2, b0), b0 = banyak sisi terbanyak antara dua himpunan titik terhubung
yang saling lepas dan TIDAK menutup V. Fokus pada graf dengan b0 < beta.
Argumen: benih, detik, banyak sisi tak pasti, b0 maksimum."""
import random, sys, time
from permainan_kueri import *

def b0(n, E):
    con = [False] * (1 << n)
    for s in range(1, 1 << n):
        V = [v for v in range(n) if s >> v & 1]
        L = comps(n, [e for e in E if s >> e[0] & 1 and s >> e[1] & 1])
        con[s] = len({L[v] for v in V}) == 1
    b = 0; full = (1 << n) - 1
    for s in range(1, full):
        if not con[s]: continue
        for t in range(1, s):
            if s & t or not con[t] or s | t == full: continue
            b = max(b, sum(((s >> x & 1) and (t >> y & 1)) or ((s >> y & 1) and (t >> x & 1)) for x, y in E))
    return b

if __name__ == "__main__":
    seed, sec, U, B = map(int, sys.argv[1:5]); random.seed(seed)
    t0 = time.time(); cnt = 0; best = {}
    K4 = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]
    while time.time() - t0 < sec:
        if random.random() < .3: n, E = 4, list(K4)
        else:
            n = random.randint(3, 5)
            E = [tuple(sorted(random.sample(range(n), 2))) for _ in range(random.randint(max(n - 1, U), U + 2))]
        if len(set(comps(n, E))) > 1: continue
        b, c = bond(n, E), b0(n, E)
        if c > B or b <= c: continue
        unc = set(random.sample(range(len(E)), U)); iv = []
        for i in range(len(E)):
            if i in unc: iv.append(random.choice([(0, 2), (1, 3), (0, 3), (1, 2)]))
            else: a = random.randint(0, 3); iv.append((a, a))
        for k in range(2, n):
            r = ratio(n, E, iv, k); cnt += 1
            if r > best.get((c, b), (0,))[0]:
                best[c, b] = (r, n, E, iv, k)
                if r > max(2, c): print("PENYANGKAL", c, b, best[c, b], flush=True)
    print("U", U, "kasus", cnt, {q: str(v[0]) for q, v in sorted(best.items())})
