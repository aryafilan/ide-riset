"""L-002, Teorema 7 versi matroid: memastikan flat peringkat r yang direntang r elemen pertama Kruskal.
Matroid biner acak (vektor GF(2) sebagai bilangan, boleh berulang) dan matroid seragam terpotong (truncation).
beta_r = maks |F' \\ F| atas flat F berperingkat r-1 dan F' berperingkat r yang memuatnya.
Memeriksa kueri <= OPT + beta_r*min(OPT, r) (Teorema 8). Argumen: benih detik"""
import random, sys, time, itertools
INF = 10 ** 9

class M:
    def __init__(s, v, cut): s.v, s.m, s.cut, s.c = v, len(v), cut, {}
    def raw(s, S):
        b = []
        for i in S:
            x = s.v[i]
            for y in b: x = min(x, x ^ y)
            if x: b.append(x)
        return len(b)
    def rk(s, S):
        S = frozenset(S)
        if S not in s.c: s.c[S] = min(s.raw(S), s.cut)
        return s.c[S]
    def cl(s, S): r = s.rk(S); return frozenset(i for i in range(s.m) if s.rk(set(S) | {i}) == r)

def greedy(A, w, r):
    T = []
    for i in sorted(range(A.m), key=lambda i: (w[i], i)):
        if len(T) == r: break
        if A.rk(T + [i]) > len(T): T.append(i)
    return T

def run(A, iv, r, oracle):
    lo = [x[0] for x in iv]; up = [x[1] for x in iv]; q = 0
    while True:
        U, L = greedy(A, up, r), greedy(A, lo, r + 1); a, b, e = up[U[-1]], lo[L[-1]], L[-1]
        if a < b: return q, lo, up
        C = A.cl(U[:-1]); Ab = [i for i in range(A.m) if (lo[i], i) < (b, e)]
        T = []
        for i in [i for i in Ab if i in C] + [i for i in Ab if i not in C]:
            if len(T) < r - 1 and A.rk(T + [i]) > len(T): T.append(i)
        Hf = A.cl(T); B = [i for i in Ab if i not in Hf]; S = list(B); cov = A.cl(C | {B[0]})
        if all(i in cov for i in B):
            f = next(i for i in Ab + [e] if i not in cov)
            if lo[f] < up[f]: S.append(f)
        assert len(set(S)) == len(S) and all(lo[i] < up[i] for i in S)
        for i in S: lo[i] = up[i] = oracle(i); q += 1

def beta(A, r):
    return max(len(A.cl(F | {e}) - F) for F in {A.cl(S) for S in itertools.combinations(range(A.m), r - 1) if A.rk(S) == r - 1} for e in range(A.m) if e not in F)

def opt(A, iv, w, r):
    P = A.cl(greedy(A, w, r)); lo = [x[0] for x in iv]; up = [x[1] for x in iv]; pts = sorted(set(lo + up + w)); best = INF
    for t in [(x + y) / 2 for x, y in zip(pts, pts[1:])]:
        out = [i for i in range(A.m) if i not in P]
        if any(w[i] < t for i in out): continue
        c = [INF if i not in P or w[i] > t else int(up[i] > t) for i in range(A.m)]
        best = min(best, sum(lo[i] < t for i in out) + sum(c[i] for i in greedy(A, c, r)))
    return best

random.seed(int(sys.argv[1])); t0 = time.time(); cnt = bad = 0; big = {}
while time.time() - t0 < float(sys.argv[2]):
    d = random.randint(2, 4); m = random.randint(d + 1, 10); v = [random.randrange(1, 2 ** d) for _ in range(m)]
    A = M(v, random.choice([d, d, max(2, d - 1)])); R = A.rk(range(m))
    if R < 2: continue
    r = random.randint(1, R - 1); D = random.choice([3, 4, 8]); iv = []
    for i in range(m):
        if random.random() < .9: x, y = sorted(random.sample(range(D + 1), 2)); iv.append((x + 1e-3 + i * 1e-6, y - 1e-3 - i * 1e-6))
        else: x = random.randint(0, D) + i * 1e-6; iv.append((x, x))
    z = random.uniform(0, D); p = random.random()
    def oracle(i):
        l, u = iv[i]
        if l == u: return l
        if random.random() < p: return l + (u - l) * random.choice([1e-4, 1 - 1e-4]) * random.uniform(.99, 1)
        return min(u - 1e-5, max(l + 1e-5, z + random.uniform(-.3, .3))) + random.uniform(-1e-7, 1e-7)
    q, lo, up = run(A, iv, r, oracle)
    if not q: continue
    w = [lo[i] if lo[i] == up[i] else oracle(i) for i in range(m)]; o = opt(A, iv, w, r); b = beta(A, r); cnt += 1
    big[b] = max(big.get(b, 0), q / o)
    if q > o + b * min(o, r): bad += 1; print("LANGGAR", v, A.cut, r, iv, w, q, o, b)
print("matroid: tak trivial", cnt, "pelanggaran", bad, {b: round(x, 3) for b, x in sorted(big.items())})
