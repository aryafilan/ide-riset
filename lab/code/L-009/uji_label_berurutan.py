"""Uji reduksi Teorema 12 (L-009): RN3DM -> label 1..N dengan sebaran nol pada graf bipartit.

Yang diperiksa:
 1. setiap himpunan baris berjumlah W pada pelabelan yang dimaksud;
 2. dari penyelesaian RN3DM diperoleh pelabelan bijektif dengan semua jumlah lingkungan sama;
 3. rank relasi pada F tepat |F|-1, jadi label F tertentu sampai pengali;
 4. pada setiap penempatan X u Y' (n kecil), semua baris terpenuhi tepat bila penempatan
    itu menyelesaikan RN3DM.
"""
import itertools
import math
import random

import networkx as nx


def pell(minimum):
    """(D, N) dengan N(N+1)/2 = 2 * T(4D) dan D >= minimum."""
    x, y = 1, 1
    while True:
        x, y = 3 * x + 4 * y, 2 * x + 3 * y
        k, N = (y - 1) // 2, (x - 1) // 2
        if k % 4 == 0 and k // 4 >= minimum:
            assert N * (N + 1) == 2 * k * (k + 1)
            return k // 4, N


def pilih(lo, hi, target):
    """Himpunan bagian {lo..hi} berjumlah target: interval lalu geser."""
    z = hi - lo + 1
    for s in range(1, z + 1):
        mn = s * lo + s * (s - 1) // 2
        mx = s * hi - s * (s - 1) // 2
        if mn <= target <= mx:
            kurang, S = target - mn, []
            for i in range(s):  # anggota terbesar digeser lebih dulu
                g = min(kurang, z - s)
                S.append(lo + s - 1 - i + g)
                kurang -= g
            assert kurang == 0 and len(set(S)) == s and sum(S) == target
            return S
    raise ValueError("tidak terjangkau")


def bangun(tau):
    n = len(tau)
    assert sum(tau) == n * (n + 1) and all(2 <= t <= 2 * n for t in tau)
    D = 1
    while True:
        D, N = pell(D)
        k = math.isqrt(4 * D + n)
        g = max(2 * k + 4, 2 * n)
        rows = 2 * (g - 3) + 2 + 2 + 2 + n
        if rows <= D and 2 * n + g + 10 < N - 4 * D:
            break
        D += 1
    W, L = D * (4 * D + 1), 4 * D
    # unsur C dinamai menurut label yang dimaksud
    X = list(range(L + 1, L + n + 1))
    F = list(range(L + n + 1, L + n + g + 1))
    Y = list(range(L + n + g + 1, L + 2 * n + g + 1))
    zlo = L + 2 * n + g + 1
    Z = list(range(zlo, N + 1))
    b = L + n
    A, rel = [], []

    def relasi(P, Q):
        assert sum(P) == sum(Q) and not set(P) & set(Q)
        T = pilih(zlo, N, W - sum(P))
        A.append(set(P) | set(T))
        A.append(set(Q) | set(T))
        rel.append((P, Q))

    for i in range(1, g - 2):
        relasi([b + i, b + i + 3], [b + i + 1, b + i + 2])
    relasi([b + 1, b + 5], [b + 2, b + 4])
    Q = list(range(b + 1, b + k + 2))
    relasi(pilih_k(b + k + 2, b + g, k, sum(Q)), Q)
    Z1 = set(pilih(zlo, N, W - sum(F)))
    Z2 = set(Z) - Z1
    A.append(Z1 | set(F))
    B2 = set(F[:n]) | set(F[-n:])
    A.append(Z2 | B2)
    target = []
    for j, t in enumerate(tau):
        s = g - n + t  # p + p' = 2b + s
        a = max(1, s - g)
        while a == s - a or not 1 <= s - a <= g:
            a += 1
        p, q = b + a, b + s - a
        A.append((Z1 | set(F) | {("x", j), ("y", j)}) - {p, q})
        target.append(p + q)
    assert len(A) == rows
    while len(A) < D:
        A.append(A[0])
    C = [("x", j) for j in range(n)] + [("y", j) for j in range(n)] + F + Z
    return dict(n=n, D=D, N=N, W=W, g=g, k=k, X=X, F=F, Y=Y, Z=Z, A=A, C=C, rel=rel, target=target)


def pilih_k(lo, hi, s, target):
    z = hi - lo + 1
    kurang = target - (s * lo + s * (s - 1) // 2)
    assert 0 <= kurang <= s * (z - s), "ukuran F kurang"
    S = []
    for i in range(s):
        g = min(kurang, z - s)
        S.append(lo + s - 1 - i + g)
        kurang -= g
    assert sum(S) == target and len(set(S)) == s
    return S


def rank_mod(rows, m, p=1_000_003):
    M, r = [dict(x) for x in rows], 0
    piv = {}
    for row in M:
        row = {c: v % p for c, v in row.items() if v % p}
        while row:
            c = min(row)
            if c not in piv:
                inv = pow(row[c], -1, p)
                piv[c] = {d: v * inv % p for d, v in row.items()}
                r += 1
                break
            f = row[c]
            for d, v in piv[c].items():
                nv = (row.get(d, 0) - f * v) % p
                if nv:
                    row[d] = nv
                else:
                    row.pop(d, None)
    return r


def graf(I):
    G = nx.Graph()
    C = set(I["C"])
    for i, A in enumerate(I["A"]):
        for sisi, S in enumerate((A, C - A)):
            for kembar in (0, 1):
                G.add_edges_from((("r", i, sisi, kembar), u) for u in S)
    return G


def label(I, x, y):
    f = {u: u for u in I["F"] + I["Z"]}
    f.update({("x", j): v for j, v in enumerate(x)})
    f.update({("y", j): v for j, v in enumerate(y)})
    h = 1
    for i in range(I["D"]):
        for sisi in (0, 1):
            f[("r", i, sisi, 0)] = h
            f[("r", i, sisi, 1)] = 4 * I["D"] + 1 - h
            h += 1
    return f


def main():
    rnd = random.Random(12)
    for n in (2, 3, 4, 5, 8):
        lam, mu = list(range(1, n + 1)), list(range(1, n + 1))
        rnd.shuffle(lam)
        rnd.shuffle(mu)
        I = bangun([p + q for p, q in zip(lam, mu)])
        D, N, W, g = I["D"], I["N"], I["W"], I["g"]
        G = graf(I)
        assert nx.is_bipartite(G) and nx.is_connected(G) and G.number_of_nodes() == N
        f = label(I, [4 * D + p for p in lam], [4 * D + n + g + q for q in mu])
        assert sorted(f.values()) == list(range(1, N + 1))
        w = {sum(f[u] for u in G[v]) for v in G}
        assert w == {W}
        r = rank_mod([{**{u: 1 for u in P}, **{u: -1 for u in Q}} for P, Q in I["rel"]], N)
        assert r == g - 1
        print(f"n={n} D={D} N={N} |F|={g} W={W}: semua jumlah lingkungan sama; rank relasi {r}=|F|-1", flush=True)
    # kasus kecil: semua sasaran dan semua penempatan sisa label
    for n in (2, 3, 4):
        ya = tidak = 0
        for tau in itertools.combinations_with_replacement(range(2, 2 * n + 1), n):
            if sum(tau) != n * (n + 1):
                continue
            I = bangun(list(tau))
            sisa = I["X"] + I["Y"]
            P = list(itertools.permutations(range(1, n + 1)))
            rn = any(all(p[j] + q[j] == tau[j] for j in range(n)) for p in P for q in P)
            # cari penempatan yang memenuhi baris sasaran, tanpa memaksa x di X
            def cari(j, bebas):
                if j == n:
                    return True
                return any(I["target"][j] - a in bebas and I["target"][j] - a != a
                           and cari(j + 1, bebas - {a, I["target"][j] - a}) for a in bebas)
            ada = cari(0, frozenset(sisa))
            assert ada == rn, (tau, ada, rn)
            ya, tidak = ya + rn, tidak + (not rn)
        print(f"n={n}: {ya} sasaran terpenuhi dan {tidak} tidak, semuanya cocok dengan RN3DM", flush=True)


if __name__ == "__main__":
    main()
