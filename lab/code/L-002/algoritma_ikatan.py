"""L-002, Teorema 7: algoritma kueri B u {f} untuk memastikan k-klaster, dan uji
   (i) kueri <= OPT + beta_k*min(OPT, n-k) (Teorema 8, lebih kuat daripada (beta_k+1)*OPT), (ii) klaim per putaran pada bukti (tiga letak ambang sertifikat).
   Argumen: benih detik nmaks Umaks mode   (mode 0: bobot acak; 1: lawan serakah acak)"""
import random, sys, time, itertools
from struktur_partisi import comps, partitions
INF = 10 ** 9

def kruskal(n, E, w, stop):
    """sisi pohon merentang minimum menurut w (seri: indeks) sampai tersisa `stop` komponen"""
    p = list(range(n)); c = n; T = []
    def f(x):
        while p[x] != x: x = p[x]
        return x
    for i in sorted(range(len(E)), key=lambda i: (w[i], i)):
        if c == stop: break
        a, b = f(E[i][0]), f(E[i][1])
        if a != b: p[a] = b; c -= 1; T.append(i)
    return [f(v) for v in range(n)], T

def state(n, E, lo, up, k):
    """kembalikan None bila pasti; jika tidak (a, b, C, Ab)"""
    _, Tu = kruskal(n, E, up, k); _, Tl = kruskal(n, E, lo, k - 1)
    a, b = up[Tu[-1]], lo[Tl[-1]]
    if a < b: return None
    C, _ = kruskal(n, E, up, k + 1); Ab, _ = kruskal(n, E, lo, k)
    return a, b, C, Ab, Tu[-1], Tl[-1]

def choose(n, E, lo, up, k, st):
    a, b, C, Ab, _, fl = st; m = len(E)
    pair = lambda i: frozenset((C[E[i][0]], C[E[i][1]]))
    inA = [i for i in range(m) if (lo[i], i) < (b, fl)]
    red = [i for i in inA if len(pair(i)) == 2]
    x = Ab[E[red[0]][0]]                       # komponen A_b yang memuat dua kelas C
    # kerutkan sisi A_b di dalam kelas C, lalu ambil ikatan: satu kelas kontraksi yang bukan titik potong
    inner = [E[i] for i in inA if len(pair(i)) == 1]
    q = comps(n, inner); nodes = {q[v] for v in range(n) if Ab[v] == x}
    best = None
    for s in nodes:
        rest = [E[i] for i in inA if q[E[i][0]] != s and q[E[i][1]] != s]
        L = comps(n, rest)
        if len({L[v] for v in range(n) if Ab[v] == x and q[v] != s}) == 1:
            B = [i for i in red if (q[E[i][0]] == s) != (q[E[i][1]] == s)]
            if best is None or len(B) < len(best): best = B
    B = best
    if len({pair(i) for i in B}) == 1:
        f = next(i for i in inA + [fl] if len(pair(i)) == 2 and pair(i) != pair(B[0]))
        return B, (f if lo[f] < up[f] else None)   # f sudah diketahui: a = b dari sisi yang sama, B cukup
    return B, None

def beta_k(n, E, k):
    r = 0
    for P in partitions(n):
        if len(set(P)) != k + 1: continue
        if len(set(comps(n, [e for e in E if P[e[0]] == P[e[1]]]))) != k + 1: continue
        d = {}
        for a, b in E:
            if P[a] != P[b]: q = frozenset((P[a], P[b])); d[q] = d.get(q, 0) + 1
        r = max(r, max(d.values()))
    return r

def opt(n, E, lo, up, w, k):
    """Teorema 5; kembalikan (ukuran, daftar (tau, himpunan)) untuk semua ambang yang optimal"""
    P, _ = kruskal(n, E, w, k); m = len(E); pts = sorted(set(lo) | set(up) | set(w)); out = []
    for t in [(x + y) / 2 for x, y in zip(pts, pts[1:])]:
        Q = []; ok = True
        for i in range(m):
            if P[E[i][0]] != P[E[i][1]]:
                if w[i] < t: ok = False; break
                if lo[i] < t: Q.append(i)
        if not ok: continue
        c = [INF if P[E[i][0]] != P[E[i][1]] or w[i] > t else (0 if up[i] < t else 1) for i in range(m)]
        L, T = kruskal(n, E, c, k)
        if any(c[i] == INF for i in T): continue
        out.append((len(Q) + sum(c[i] for i in T), t, set(Q) | {i for i in T if c[i]}))
    r = min(o[0] for o in out)
    return r, [o[1:] for o in out if o[0] == r], P

def run(n, E, iv, k, oracle):
    lo = [x[0] for x in iv]; up = [x[1] for x in iv]; log = []
    while True:
        st = state(n, E, lo, up, k)
        if st is None: return log, lo, up
        B, f = choose(n, E, lo, up, k, st); S = B + ([f] if f is not None else [])
        assert all(lo[i] < up[i] for i in S) and len(set(S)) == len(S)
        log.append((st[0], st[1], B, f))
        for i in S: lo[i] = up[i] = oracle(i, lo, up, E, k)

if __name__ == "__main__":
    seed, sec, N, UM, mode = int(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
    random.seed(seed); t0 = time.time(); cnt = nt = bad = 0; big = {}; tight = {}; mc = {"tengah": 0, "rendah": 0, "tinggi": 0}
    while time.time() - t0 < sec:
        n = random.randint(3, N); m = random.randint(n - 1, max(n, UM + 2))
        E = [tuple(random.sample(range(n), 2)) for _ in range(m)]
        if len(set(comps(n, E))) > 1: continue
        k = random.randint(2, n - 1); D = random.choice([3, 4, 8]); iv = []
        for i in range(m):
            if i < UM and random.random() < .9: x, y = sorted(random.sample(range(D + 1), 2)); iv.append((x + 1e-3 + i * 1e-6, y - 1e-3 - i * 1e-6))
            else: x = random.randint(0, D) + i * 1e-6; iv.append((x, x))
        z = random.uniform(0, D); br = random.random()
        def oracle(i, lo, up, E, k):
            l, u = iv[i]
            if mode == 0: return random.uniform(l, u)
            g = random.random()                # nilai dekat ujung atau dekat satu ambang z
            if g < br: return l + (u - l) * random.choice([1e-4, 1 - 1e-4]) * random.uniform(.99, 1)
            return min(u - 1e-5, max(l + 1e-5, z + random.uniform(-.3, .3))) + random.uniform(-1e-7, 1e-7)
        log, lo, up = run(n, E, iv, k, oracle); cnt += 1
        if not log: continue
        nt += 1; w = [lo[i] if lo[i] == up[i] else oracle(i, lo, up, E, k) for i in range(m)]
        q = sum(len(B) + (f is not None) for _, _, B, f in log)
        r, sols, P = opt(n, E, [x[0] for x in iv], [x[1] for x in iv], w, k); bk = beta_k(n, E, k)
        x = q / r / (bk + 1); big[bk] = max(big.get(bk, 0), q / r)
        if q > r + bk * min(r, n - k): bad += 1; print("LANGGAR", n, E, iv, k, w, q, r, bk, flush=True)
        for t, Q in sols:                      # klaim per putaran
            for a, b, B, f in log:
                S = set(B) | ({f} if f is not None else set())
                if len(B) > bk: bad += 1; print("|B| > beta_k", n, E, iv, k)
                if t <= b:
                    mc["rendah"] += 1; ok = bool(set(B) & Q)
                elif t >= a:
                    mc["tinggi"] += 1; ok = any(i in Q and P[E[i][0]] != P[E[i][1]] for i in S)
                else:
                    mc["tengah"] += 1; ok = all(iv[i][0] < t < iv[i][1] for i in S)
                if not ok: bad += 1; print("KLAIM GAGAL", n, E, iv, k, w, t, a, b, B, f, Q, flush=True)
    print("instance", cnt, "tak trivial", nt, "pelanggaran", bad, "putaran", mc, "rasio terbesar", {b: round(v, 3) for b, v in sorted(big.items())})
