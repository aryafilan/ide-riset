"""Uji Teorema 6 (L-004): harga terburuk m taraf = (1/m + o(1)) chi_m^(1-1/m).

1. Batas bawah eksak  LB(a,m) = a^(m-1) / (1 + sum_{j=2..m} prod_{i=1..j-2} (1+a^-i))
   dibandingkan dengan batas atas eksak skema m kelompok pada konstruksi chi_j = a^j.
2. Skema dibangun sungguhan pada konstruksi kecil: kesahan, ketersarangan, banyak kelas.
3. Argumen sel (riwayat tipe) dijalankan pada pewarnaan tersarang acak:
   koordinat pada riwayat harus tetap, banyak sel per kelas dan ukuran B_j sesuai batas.
4. Batas atas umum untuk barisan chi sembarang.
Jalankan: python3 harga_tajam_1_per_m.py
"""
import itertools, random
from fractions import Fraction as F
from collections import defaultdict

def penyebut(a, m):
    s, p = F(1), F(1)
    for j in range(2, m + 1):
        if j > 2: p *= 1 + F(1, a ** (j - 2))
        s += p
    return s

def LB(a, m): return F(a ** (m - 1)) / penyebut(a, m)

def rasio_skema(chi, s):
    """chi[0]=1, chi[1..m]; s[1..m] banyak kelas C_m pada tiap kelompok; kelompok kosong tak dihitung."""
    m = len(chi) - 1
    return max(F(sum(s[i] * chi[i-1] for i in range(1, l+1))
               + sum(chi[i-1] for i in range(l+1, m+1) if s[i]), chi[l]) for l in range(1, m+1))

def skema_umum(chi):
    """Terbaik antara skema m kelompok (s_i sebanding chi_i/chi_{i-1}) dan skema satu kelompok."""
    m, N = len(chi) - 1, chi[-1]
    x = [None] + [F(chi[i], chi[i-1]) for i in range(1, m+1)]
    best = None
    for bits in range(1, 2 ** m):
        I = [i for i in range(1, m+1) if bits >> (i-1) & 1]
        R = F(N) / sum(x[i] for i in I); s = [0] * (m+1); sisa = N
        for i in I:
            t = min(sisa, -((-R * x[i]) // 1)); s[i] = int(t); sisa -= s[i]
        r = rasio_skema(chi, s)
        if best is None or r < best: best = r
    return best

def bangun(a, m): return list(itertools.product(*[range(a ** i) for i in range(1, m+1)]))

def bebas(X, j):  # X himpunan bebas pada G_j: setiap pasangan sama pada suatu koordinat >= j
    return all(any(p[i] == q[i] for i in range(j-1, len(p))) for p, q in itertools.combinations(X, 2))

def kelas(V, f):
    d = defaultdict(list)
    for v in V: d[f(v)].append(v)
    return d

def uji_skema(a, m):
    V = bangun(a, m); N = a ** m; chi = [a ** j for j in range(m+1)]
    s = [0] + [N // m + (i < N % m) for i in range(m)]
    grup = [i for i in range(1, m+1) for _ in range(s[i])]
    def lab(v, l):
        i = grup[v[m-1]]; c = v[i-2] if i >= 2 else 0
        return (i, c, v[m-1]) if l >= i else (i, c)
    ks = []
    for l in range(1, m+1):
        K = kelas(V, lambda v: lab(v, l)); ks.append(len(K))
        assert all(bebas(X, l) for X in K.values())
        if l > 1: assert all(len({lab(v, l-1) for v in X}) == 1 for X in K.values())
    r = max(F(k, chi[l+1]) for l, k in enumerate(ks))
    assert r == rasio_skema(chi, s)
    assert r >= LB(a, m)
    return ks, r

def rantai_acak(V, a, m, rng):
    """Pewarnaan tersarang acak: tiap kelas induk dipecah serakah menurut urutan acak."""
    P = [[V]]
    for j in range(1, m+1):
        baru = []
        for Y in P[-1]:
            Y = Y[:]; rng.shuffle(Y); K = []
            for v in Y:
                for X in rng.sample(K, len(K)):
                    if all(any(v[i] == q[i] for i in range(j-1, m)) for q in X): X.append(v); break
                else: K.append([v])
            baru += K
        P.append(baru)
    return P[1:]

def uji_sel(a, m, P, rng):
    V = [v for X in P[0] for v in X]; tipe = {}; H = {v: () for v in V}
    B = defaultdict(int); sel_awal = {v: 0 for v in V}; nomor = 1
    for j in range(1, m+1):
        sel = defaultdict(list)
        for x, X in enumerate(P[j-1]):
            for v in X: sel[(x, sel_awal[v])].append(v)
        for (x, _), Q in sel.items():
            q = rng.choice(Q)
            for p in Q:
                if j == 1 or tipe[p] < j:
                    assert j == 1 or tipe[p] == j - 1
                    tipe[p] = rng.choice([i for i in range(j, m+1) if p[i-1] == q[i-1]])
                    H[p] += (tipe[p],)
                    if tipe[p] == m: B[j] += 1
        cek = defaultdict(list)
        for x, X in enumerate(P[j-1]):
            for v in X: cek[(x, H[v])].append(v)
        for (x, h), Q in cek.items():
            assert all(len({v[i-1] for v in Q}) == 1 for i in h), "koordinat riwayat tidak tetap"
            for v in Q: sel_awal[v] = nomor
            nomor += 1
    assert sum(B.values()) == len(V)
    k = [len(X) for X in P]; r = max(F(k[j-1], a ** j) for j in range(1, m+1)); p = F(1)
    for j in range(1, m+1):
        if j > 2: p *= 1 + F(1, a ** (j-2))
        assert F(B[j], len(V)) <= r * F(1, a ** (m-1)) * p, "batas B_j dilanggar"
    assert r >= LB(a, m)
    return r

if __name__ == "__main__":
    print("a m | LB | skema m kelompok terbaik | keduanya dibagi a^(m-1)/m")
    for m in (2, 3, 4, 5):
        for a in (2, 3, 5, 10, 100, 1000):
            up = skema_umum([a ** j for j in range(m+1)]); lo = LB(a, m); b = F(a ** (m-1), m)
            assert lo <= up
            print(a, m, "|", round(float(lo), 4), "|", round(float(up), 4), "|", round(float(lo/b), 4), round(float(up/b), 4))
    for a, m in ((2, 2), (3, 2), (4, 2), (2, 3), (3, 3)): print("skema nyata", a, m, *uji_skema(a, m))
    rng = random.Random(1); n = 0
    for a, m, ulang in ((2, 2, 2000), (3, 2, 1000), (4, 2, 300), (2, 3, 1000)):
        V = bangun(a, m); mn = min(uji_sel(a, m, rantai_acak(V, a, m, rng), rng) for _ in range(ulang)); n += ulang
        print("argumen sel", a, m, ulang, "rantai, rasio terkecil", float(mn), "LB", float(LB(a, m)))
    print("batas atas umum: maks rasio/(chi_m^(1-1/m)/m) pada barisan acak")
    for m in (2, 3, 4):
        for e in (3, 6, 9, 12, 18):
            N = 10 ** e; mx = 0
            for _ in range(1500):
                c = sorted(int(10 ** rng.uniform(0, e)) for _ in range(m-1)) + [N]
                if rng.random() < .5: c = sorted(max(1, min(N, int(N ** ((i+1)/m) * 10 ** rng.uniform(-.3, .3)))) for i in range(m-1)) + [N]
                mx = max(mx, float(skema_umum([1] + c)) / (N ** (1 - 1/m) / m))
            print(m, "N=1e%d" % e, round(mx, 4))
