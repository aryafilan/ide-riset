"""Telaah Proposisi 11 dan uji Teorema 12-13 pada L-004 (kode baru, tidak memakai skema_bertingkat_m3.py).

Mode:
  prop11     : tabel Proposisi 11 dibangun pada rantai graf ACAK (bukan graf hasil kali), lalu diperiksa dari definisi.
  struktur   : pewarnaan berjenjang acak pada [a]x[n]x[N]; memeriksa setiap langkah bukti Teorema 13.
  universal  : harga eksak (penelusuran lengkap) rantai acak dibandingkan dengan harga graf hasil kali (Teorema 12).
  konstanta  : c_a(y), titik peralihan y^2=a(a-1), dan nisbah terbesar terhadap Phi.
"""
import itertools, random, sys
from fractions import Fraction as F
from collections import defaultdict
from math import sqrt

def cocok(p, q, j):  # tidak bertetangga pada H_j (j=0,1,2)
    return any(p[i] == q[i] for i in range(j, len(p)))

def prop11(rng, ulang=600):
    for _ in range(ulang):
        a, n, N = rng.randint(2, 4), rng.randint(4, 6), rng.randint(6, 9)
        V = [(rng.randrange(a), rng.randrange(n), rng.randrange(N)) for _ in range(40)]
        # rantai graf acak yang C_1,C_2,C_3-nya sah
        E = [set(), set(), set()]
        for u, v in itertools.combinations(range(40), 2):
            taraf = [j for j in range(3) if not cocok(V[u], V[v], j)]
            if taraf and rng.random() < .8:
                for l in range(rng.choice(taraf), 3): E[l].add((u, v))
        s, t = rng.randint(0, N - 1), rng.randint(0, n - 1)
        cepat, buka = set(rng.sample(range(N), s)), set(rng.sample(range(n), t))
        def w(p):
            x, y, z = p
            if z in cepat: return ('x', x), ('xz', x, z), ('xz', x, z)
            if y in buka: return ('y', y), ('y', y), ('yz', y, z)
            return ('x', x), ('xy', x, y), ('xyz', x, y, z)
        c = [w(p) for p in V]
        for j in range(3): assert all(c[u][j] != c[v][j] for u, v in E[j])
        for u, v in itertools.combinations(range(40), 2):
            for j in (1, 2): assert c[u][j] != c[v][j] or c[u][j-1] == c[v][j-1]
        k = [len({q[j] for q in c}) for j in range(3)]
        assert k[0] <= a + t and k[1] <= a*s + t + a*(n-t) and k[2] <= a*s + (N-s)*(t + a*(n-t))
    print('prop11:', ulang, 'rantai acak lolos')

def pecah(rng, titik, j, gaya):
    """Bagi himpunan titik menjadi himpunan bebas H_j secara serakah dengan benih acak."""
    sisa = list(titik); hasil = []
    while sisa:
        p = rng.choice(sisa); g = rng.choice(gaya)
        if g == 'bintang':
            i = rng.randrange(j, 3); K = [q for q in sisa if q[i] == p[i]]
        else:
            if g == 'hm':  # titik asing dahulu, lalu bintang y
                i = 1; urut = sorted(sisa, key=lambda q: (q[1] != p[1], rng.random()))
                asing = [q for q in sisa if q[1] != p[1]]
                K = [rng.choice(asing)] if asing else [p]
            else:
                urut = rng.sample(sisa, len(sisa)); K = [p]
            for q in urut:
                if q not in K and all(cocok(q, r, j) for r in K): K.append(q)
        hasil.append(K); S = set(K); sisa = [q for q in sisa if q not in S]
    return hasil

def struktur(rng, ulang=1500):
    positif = campur = 0
    for _ in range(ulang):
        a, n, N = rng.randint(2, 3), rng.randint(3, 5), rng.randint(4, 8)
        V = list(itertools.product(range(a), range(n), range(N)))
        gaya = rng.choice([['bintang'], ['bintang', 'hm'], ['hm'], ['acak'], ['bintang', 'hm', 'acak']])
        L1 = pecah(rng, V, 0, gaya)
        L2 = [(i, K) for i, X in enumerate(L1) for K in pecah(rng, X, 1, gaya)]
        L3 = [(i, K) for i, (_, X) in enumerate(L2) for K in pecah(rng, X, 2, gaya)]
        T, E1, jenis = set(), set(), {}
        for i, X in enumerate(L1):
            if len({p[0] for p in X}) == 1: jenis[i] = 'x'; continue
            # pilih y0 dari pasangan yang berbeda x tetapi sama y
            y0 = next((p[1] for p in X for q in X if p[0] != q[0] and p[1] == q[1]), None)
            if y0 is None:
                assert len({p[2] for p in X}) == 1; jenis[i] = 'z'; ek = X
            else:
                jenis[i] = 'y'; T.add(y0); ek = [p for p in X if p[1] != y0]; campur += bool(ek)
            assert len(ek) <= 2*a*n; E1 |= set(ek)
        sig, E2 = set(), set()
        for i, K in L2:
            ys, zs = {p[1] for p in K}, {p[2] for p in K}
            assert len(ys) == 1 or len(zs) == 1
            if len(zs) == 1:
                if jenis[i] == 'x': sig.add((K[0][0], K[0][2]))
                else:
                    b = [p for p in K if p not in E1]; assert len(b) <= a; E2 |= set(b)
        k1, k2, k3 = len(L1), len(L2), len(L3); buruk = E1 | E2
        assert len(T) <= k1 and len(sig) <= k2 and len(E1) <= 2*a*n*k1 and len(E2) <= a*k2
        kanan = 0
        for z in range(N):
            i = sum((x, z) in sig for x in range(a))
            kanan += len(T)*(i < a) + (n-len(T))*(a-i)
        assert k3 >= kanan - len(buruk); positif += kanan > len(buruk)
        assert kanan >= (N - F(len(sig), a))*(a*n - (a-1)*len(T))
    print('struktur:', ulang, 'pewarnaan;', positif, 'dengan ruas kanan positif;', campur, 'kelas bukan bintang')

def dapat(V, adj, k):
    """Adakah pewarnaan berjenjang dengan paling banyak k[j] warna? Penelusuran lengkap berurutan titik."""
    m = len(k); warna = []  # warna[v] = tuple label per taraf (label taraf j global)
    induk = [dict() for _ in range(m)]
    def maju(v):
        if v == len(V): return True
        def pilih(j, jal):
            if j == m:
                warna.append(tuple(jal))
                if maju(v+1): return True
                warna.pop(); return False
            ada = [c for c, p in induk[j].items() if j == 0 or p == jal[-1]]
            for c in ada:
                if all(warna[u][j] != c for u in adj[j][v] if u < v):
                    if pilih(j+1, jal+[c]): return True
            if len(induk[j]) < k[j]:
                c = len(induk[j]); induk[j][c] = jal[-1] if j else None
                if pilih(j+1, jal+[c]): return True
                del induk[j][c]
            return False
        return pilih(0, [])
    return maju(0)

def universal(rng):
    for prof in [(2, 3), (2, 4), (2, 2, 3), (2, 3, 3)]:
        m = len(prof); V = list(itertools.product(*map(range, prof)))
        adj = [[[u for u in range(len(V)) if not cocok2(V[u], V[v], j)] for v in range(len(V))] for j in range(m)]
        layak = [k for k in itertools.product(*[range(c, prof[-1]*prof[0]+1) for c in prof])
                 if all(k[i] <= k[i+1] for i in range(m-1)) and dapat(V, adj, k)]
        n_uji = 0
        for _ in range(60):
            W = [rng.choice(V) for _ in range(9)]
            A = [[set() for _ in W] for _ in range(m)]
            for u, v in itertools.combinations(range(9), 2):
                tr = [j for j in range(m) if not cocok2(W[u], W[v], j)]
                if tr:
                    for l in range(rng.choice(tr), m): A[l][u].add(v); A[l][v].add(u)
            for k in minimal(layak): assert dapat(W, A, k); n_uji += 1
        r = min(max(F(x, y) for x, y in zip(k, prof)) for k in layak)
        print('universal', prof, 'harga graf hasil kali', r, 'k minimal', minimal(layak), n_uji, 'uji rantai acak lolos')

def cocok2(p, q, j): return any(p[i] == q[i] for i in range(j, len(p)))
def minimal(L): return [k for k in L if not any(q != k and all(x <= y for x, y in zip(q, k)) for q in L)]

def c_rumus(a, y):
    if y*y <= a*(a-1): return a*y/(a+y*y)
    B = y*y + a*a - a + 1
    return (B - sqrt(B*B - 4*a*(a-1)*y*y))/(2*(a-1)*y)

def konstanta():
    g = lambda a, y, c: max(0, 1-y*c/a)*(a*y-(a-1)*min(a*c, y))
    for a in range(2, 9):
        for y in [i/50 for i in range(1, 1500)]:
            lo, hi = 0, a*y+1
            for _ in range(80):
                mid = (lo+hi)/2
                if g(a, y, mid) > mid: lo = mid
                else: hi = mid
            assert abs(lo-c_rumus(a, y)) < 1e-9, (a, y, lo, c_rumus(a, y))
        f = lambda y: c_rumus(a, y)*(y*y+a)/(a*y)
        lo, hi = sqrt(a*(a-1)), 10*a
        y = max((lo+(hi-lo)*i/200000 for i in range(200001)), key=f)
        print('a=%d peralihan y=%.4f; nisbah terbesar P/Phi=%.6f pada y=%.4f' % (a, lo, f(y), y))
    print('c_2(2) =', c_rumus(2, 2), (7-sqrt(17))/4)

if __name__ == '__main__':
    rng = random.Random(20261226); m = sys.argv[1:] or ['prop11', 'struktur', 'konstanta', 'universal']
    if 'prop11' in m: prop11(rng)
    if 'struktur' in m: struktur(rng)
    if 'konstanta' in m: konstanta()
    if 'universal' in m: universal(rng)
