"""Telaah mandiri Teorema 10 (L-004), ditulis dari pernyataan dan buktinya.

Mode 'skema' : bangun skema butir 3 (dan butir 1) pada profil acak, hitung rasio
               sebenarnya dari definisi skema (ukuran kelompok bulat), lalu bandingkan
               dengan batas pada bukti. Perbandingan memakai Fraction; hanya omega
               dan U* yang dibulatkan ke atas/bawah sebagai bilangan rasional tetap.
Mode 'lengkap': bangun graf pelengkapan butir 2 secara nyata pada profil kecil dan
               periksa sarang, bilangan kromatik, serta ketersediaan syarat (S).
"""
import random, sys, itertools
from fractions import Fraction as F
from math import log, sqrt, floor, ceil

def D(n): return n[0] + sum(F(b, a) - 1 for a, b in zip(n, n[1:]))

def kelompok(chi, d):
    out, awal = [], None
    for c in chi:
        if awal is None or c > (1 + d) * awal: out.append(c); awal = c
        else: out[-1] = c
    return out

def rasio(n, I, s):
    """Rasio sebenarnya: kelompok i memakai C_{i-1} (taraf < i), C_{i-1}^C_m (taraf >= i)."""
    m = len(n); chi = [1] + n; r = F(0)
    for l in range(1, m + 1):
        k = sum(s[i] * chi[i-1] if i <= l else chi[i-1] for i in I if s[i] > 0)
        r = max(r, F(k, n[l-1]))
    return r

def bagi(N, kap):
    """Bulatkan ke bawah lalu tambah satu; jumlah tepat N dan s_i <= kap_i + 1."""
    s = {i: floor(c) for i, c in kap.items()}; sisa = N - sum(s.values())
    if sisa < 0:
        for i in s:
            t = min(s[i], -sisa); s[i] -= t; sisa += t
    for i in s:
        if sisa > 0: s[i] += 1; sisa -= 1
    assert sisa == 0
    return s

def butir3(chi, d):
    n = kelompok(chi, d); mu = len(n); N = n[-1]; K = 2 * (1 + d) / d
    assert D(chi) <= D(n) <= (1 + d) * D(chi)
    if mu == 1: return None
    x = [None, n[0]] + [F(b, a) for a, b in zip(n, n[1:])]
    w = F(max(1, round(1000 * sqrt(log(N)))), 1000); e = 1 / w
    U0 = (1 + F(1, n[0])) * N / D(n)
    J = [i for i in range(1, mu + 1) if i == 1 or n[i-2] <= e * n[0] * U0]; p = len(J)
    ist = max(i for i in range(2, mu + 1) if n[i-2] <= n[0] * U0)
    mahal = ist > p and x[ist] >= w
    I = J + [ist] if mahal else J; h = n[ist-2] if mahal else 0
    DI = n[0] + sum(x[i] - 1 for i in I if i >= 2)
    assert DI >= F(n[0], n[0] + 1) * D(n) - 2 * w, ('hilang', chi)
    U = max(U0, F(N + h) / DI); assert h <= n[0] * U0 and h * w <= N
    kap = {i: (U * n[0] - h if i == 1 else U * (x[i] - 1)) for i in I}
    r = rasio(n, I, bagi(N, kap)); batas = U + 1 + K + K * e * U0
    assert r <= batas, ('rasio', chi, float(r), float(batas))
    return mahal, float(U / U0)

def butir1(chi):
    n = kelompok(chi, 1); mu = len(n); N = n[-1]
    x = [None, n[0]] + [F(b, a) for a, b in zip(n, n[1:])]; best = None
    for q in range(1, mu + 1):
        Dq = n[0] + sum(x[i] - 1 for i in range(2, q + 1)); R = N / F(Dq)
        kap = {i: R * n[0] if i == 1 else R * (x[i] - 1) for i in range(1, q + 1)}
        r = rasio(n, range(1, q + 1), bagi(N, kap)); best = r if best is None else min(best, r)
    Phi = N / F(D(chi)); assert 2 * best <= 25 * Phi, ('b1', chi)
    return float(2 * best / Phi)

def acak(rng):
    N = 10 ** rng.choice([2, 4, 8, 16, 32, 64]); m = rng.choice([2, 3, 4, 6, 10, 25, 60])
    g = rng.choice([1, 1, 2, 4]); L = log(N)
    v = [2 + int(2.718281828 ** (L * rng.random() ** g)) for _ in range(m - 1)]
    if rng.random() < .4: v.append(rng.choice([2, 3, 5]))
    return sorted(min(c, N) for c in v) + [N]

def kromatik(V, E):
    adj = {v: set() for v in V}
    for a, b in E: adj[a].add(b); adj[b].add(a)
    urut = sorted(V, key=lambda v: -len(adj[v]))
    for k in range(1, len(V) + 1):
        c = {}
        def go(i, dipakai):
            if i == len(urut): return True
            v = urut[i]
            for t in range(min(dipakai + 1, k)):
                if all(c.get(u) != t for u in adj[v]):
                    c[v] = t
                    if go(i + 1, max(dipakai, t + 1)): return True
                    del c[v]
            return False
        if go(0, 0): return k

def lengkap():
    banyak = 0
    for chi in [(2,2,3),(2,3,3),(2,3,4),(2,2,3,4),(2,3,4,4),(3,3,4,5),(2,3,5,5)]:
        m = len(chi)
        for r in range(0, m):
            for pilih in itertools.combinations(range(m - 1), r):
                pil = list(pilih) + [m - 1]; n = [chi[i] for i in pil]
                P = list(itertools.product(*[range(a) for a in n]))
                if len(P) > 40: continue
                Es = []
                for l in range(m):
                    E = {(('q', a), ('q', b)) for a in range(chi[l]) for b in range(a)}
                    bawah = [t for t, i in enumerate(pil) if i <= l]
                    if bawah:
                        j = bawah[-1]
                        E |= {(p, q) for p, q in itertools.combinations(P, 2) if all(p[i] != q[i] for i in range(j, len(n)))}
                    Es.append(E)
                    assert kromatik(P + [('q', a) for a in range(chi[-1])], E) == chi[l], (chi, pil, l)
                assert all(a <= b for a, b in zip(Es, Es[1:])); banyak += 1
    print('pelengkapan: ', banyak, 'pasangan (profil, taraf terpilih), tanpa pelanggaran')

if __name__ == '__main__':
    mode = sys.argv[1] if len(sys.argv) > 1 else 'skema'
    if mode == 'lengkap': lengkap()
    else:
        rng = random.Random(20261226); mah = hit = 0; w1 = 0; wU = 0
        for _ in range(int(sys.argv[2]) if len(sys.argv) > 2 else 6000):
            chi = acak(rng); w1 = max(w1, butir1(chi))
            for d in (F(1), F(1, 2), F(1, 5)):
                t = butir3(chi, d)
                if t: hit += 1; mah += t[0]; wU = max(wU, t[1])
        print('butir 3:', hit, 'kasus,', mah, 'memakai kelompok mahal; U/U* terbesar', round(wU, 3))
        print('butir 1: nilai terbesar 2*rasio/Phi =', round(w1, 3), '(batas 25)')
