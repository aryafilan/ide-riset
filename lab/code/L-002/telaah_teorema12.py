"""Telaah mandiri Teorema 12 (L-002), ditulis tanpa memakai kriteria kombinatorialnya.

W mengenai semua sertifikat jika dan hanya jika mengueri SEMUA elemen di luar W
tidak pernah dapat memastikan hasil, apa pun jawabannya. Uji kepastian memakai
definisi: ada tau dengan rank{u<tau} >= r >= rank{l<tau}.
W dibangun persis menurut aturan teorema (termasuk pilihan f dan pembuangan elemen terkueri).
Pakai: python3 telaah_teorema12.py benih detik
"""
import random, sys, time
from itertools import combinations, product
random.seed(int(sys.argv[1])); batas = time.time() + float(sys.argv[2])

def rank_graf(sisi, n):
    m = len(sisi); rk = [0] * (1 << m)
    for S in range(1 << m):
        p = list(range(n))
        def cari(x):
            while p[x] != x: x = p[x]
            return x
        for i in range(m):
            if S >> i & 1:
                a, b = cari(sisi[i][0]), cari(sisi[i][1])
                if a != b: p[a] = b; rk[S] += 1
    return rk

def uji(rk, m, r, l, u):
    F = (1 << m) - 1
    cl = lambda S: sum(1 << i for i in range(m) if rk[S | 1 << i] == rk[S])
    flat = [S for S in range(1 << m) if cl(S) == S]
    fr = [S for S in flat if rk[S] == r]; fh = [S for S in flat if rk[S] == r - 1]
    modular = all(rk[X] + rk[Y] == rk[X & Y] + rk[X | Y]
                  for P in fr for X, Y in combinations([S for S in flat if S & ~P == 0], 2))
    if not modular: return None
    taus = [t + .5 for t in range(-1, max(u) + 1)]
    him = lambda v, t: sum(1 << i for i in range(m) if v[i] < t)
    if any(rk[him(u, t)] >= r >= rk[him(l, t)] for t in taus): return None
    ou = sorted(range(m), key=lambda i: u[i]); ol = sorted(range(m), key=lambda i: l[i])
    def rakus(o, q):
        S = 0; terakhir = None
        for i in o:
            if rk[S] == q: break
            if rk[S | 1 << i] > rk[S]: S |= 1 << i; terakhir = i
        return cl(S), terakhir
    C, _ = rakus(ou, r - 1); C1, e = rakus(ou, r); a = u[e]
    _, g = rakus(ol, r + 1); b = l[g]
    pasangan = [P & ~H for P in fr for H in fh if H & ~P == 0 and P & C & ~H == 0]
    B = max(pasangan, key=lambda S: [S >> i & 1 for i in ol])
    beta = max(bin(P & ~H).count('1') for P in fr for H in fh if H & ~P == 0)
    calon = [None] if any(B >> i & 1 and l[i] < a and not C1 >> i & 1 for i in range(m)) else \
        [i for i in range(m) if not C1 >> i & 1 and l[i] <= b]
    assert calon
    for f in calon:
        W = B | (1 << f if f is not None else 0)
        assert bin(W).count('1') <= beta + 1
        W &= sum(1 << i for i in range(m) if l[i] < u[i])
        for t in taus:
            pil = []
            for i in range(m):
                if W >> i & 1 or l[i] == u[i]: pil.append([(l[i] < t, u[i] < t)])
                else: pil.append([(x, x) for x in ((True,) if l[i] < t else ()) + ((False,) if u[i] > t else ())])
            for v in product(*pil):
                L = sum(1 << i for i in range(m) if v[i][0]); U = sum(1 << i for i in range(m) if v[i][1])
                if rk[U] >= r >= rk[L]: return False, r, beta
    return True, r, beta

hasil = {}
while time.time() < batas:
    n = random.randint(3, 6); m = random.randint(3, 8)
    sisi = [tuple(random.sample(range(n), 2)) for _ in range(m)]
    rk = rank_graf(sisi, n); R = rk[-1]
    if R < 2: continue
    r = random.randint(1, R - 1)
    # ujung selang semuanya berbeda; sebagian elemen sudah dikueri (l=u)
    titik = random.sample(range(2 * m), 2 * m); l, u = [], []
    for i in range(m):
        x, y = sorted(titik[2 * i:2 * i + 2])
        if random.random() < .25: y = x
        l.append(x); u.append(y)
    h = uji(rk, m, r, l, u)
    if h is None: continue
    if not h[0]: print("GAGAL", sisi, r, l, u); break
    k = (min(r, 3), h[2]); hasil[k] = hasil.get(k, 0) + 1
print("keadaan belum pasti (r dibatasi 3, beta):", dict(sorted(hasil.items())), "total", sum(hasil.values()))
