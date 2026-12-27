"""Uji Teorema 11: radius umpan tak terhampiri walaupun semua bobot sama.

Setiap kriteria dasar disalin K kali. Salinan bernilai sama diringkas dengan
kelipatan, jadi semua hitungan "ya" dan uji jangkar eksak (rasional).
"""
import itertools, random
from fractions import Fraction as Fr
import networkx as nx
import sympy as sp

H = Fr(1, 2)
h0 = lambda s: s + s * s
h1 = lambda s: s + 3 * s * s


def data(G, k, rho0, R, C=150000):
    n = G.number_of_nodes()
    sig, tau = 1 / (1 + Fr(rho0)), 1 / (1 + Fr(R))
    D = 1 - sig
    K = int(C * n**3 / (D * D)) + 1
    zi = int(90 / tau**3) + 1
    z = Fr(1, zi)
    q1 = z * (3 - z) / (2 * (1 + z * z))
    q2 = H - z * (1 + 3 * z) / (2 * (1 + z * z))
    assert q1 + 2 * q1**2 + q2 + 2 * q2**2 == 1
    eta = D * D / 200
    H0 = k * h0(Fr(1)) + (n - k) * h0(sig)
    H1 = k * h1(Fr(1)) + (n - k) * h1(sig)
    alt = {}
    alt['jangkar'] = (q1, q2 + z * Fr(n, K), [H] * n)
    kend = lambda r, t: (Fr(0), H - r / (6 * K), t)
    alt['A'] = kend(-(H0 + eta), [Fr(0)] * n)
    alt['B'] = kend(H1 - eta, [Fr(1)] * n)
    for v in range(n):
        alt['L', v] = kend(h1(sig) - eta / n, [Fr(1) if u == v else H for u in range(n)])
    for a, b in G.edges:
        alt['E', a, b] = kend(-(h0(Fr(1)) + h0(sig) + D),
                              [Fr(0) if u in (a, b) else H for u in range(n)])
    alt['bantu1'] = (Fr(1), Fr(0), [Fr(1)] * n)
    alt['bantu2'] = (Fr(0), Fr(1), [Fr(1)] * n)
    return dict(n=n, K=K, z=z, sig=sig, tau=tau, D=D, eta=eta, alt=alt)


def selisih(d, S1, S2, s):
    """S1,S2: daftar (kelipatan, nilai) salinan dasar. Positif = p unggul.
    Memakai N dan M' langsung dari definisi, bukan rumus yang disederhanakan."""
    def NM(a, b, t):
        N = sum(m * (1 - x * a)**2 for m, x in S1) + sum(m * (1 - x * b)**2 for m, x in S2)
        M = sum(m * (x * a)**2 for m, x in S1) + sum(m * (x * b)**2 for m, x in S2)
        N += sum((1 - x * y)**2 for x, y in zip(s, t))
        M += sum((x * y)**2 for x, y in zip(s, t))
        return N, M
    Np, Mp = NM(Fr(0), H, [H] * d['n'])
    c = Np / Mp
    return {k: -(NM(*a)[0] - c * NM(*a)[1]) for k, a in d['alt'].items()}


def uji_identitas():
    s, z, A, y = sp.symbols('s z A y')
    assert sp.simplify((1 - s / 2)**2 - s**2 / 4 - (1 - s)) == 0
    print('identitas N-M\'=sum(1-s) benar')


def uji_ya_tidak(rng):
    ya = tidak = 0
    terbaik = None
    for n in (2, 3, 4):
        for G0 in nx.graph_atlas_g():
            if G0.number_of_nodes() != n:
                continue
            G = nx.convert_node_labels_to_integers(G0)
            for k in range(1, n + 1):
                bebas = [S for S in itertools.combinations(range(n), k)
                         if not any(a in S and b in S for a, b in G.edges)]
                for rho0, R in ((1, 1), (Fr(1, 4), 10), (1, 1000), (3, 10**6)):
                    d = data(G, k, rho0, R)
                    K = d['K']
                    if bebas:
                        s = [Fr(1) if v in bebas[0] else d['sig'] for v in range(n)]
                        r = selisih(d, [(K, Fr(1))], [(K, Fr(1))], s)
                        assert min(r.values()) > 0, (G.edges, k, rho0, R, r)
                        ya += 1
                    else:
                        tidak += 1
                        # semua pilihan dua nilai, ditambah titik acak
                        cal = [[Fr(1) if b else d['sig'] for b in B]
                               for B in itertools.product((0, 1), repeat=n)]
                        cal += [[d['sig'] + d['D'] * Fr(rng.randrange(1001), 1000)
                                 for _ in range(n)] for _ in range(60)]
                        for s in cal:
                            r = selisih(d, [(K, Fr(1))], [(K, Fr(1))], s)
                            m = min(r.values())
                            assert m <= 0, 'PENYANGKAL'
                            x = float(m / d['D']**2)
                            terbaik = x if terbaik is None else max(terbaik, x)
    print(f'instance ya {ya} menang (eksak); instance tidak {tidak} tanpa penyangkal;'
          f' sela terbaik/D^2 = {terbaik:.4f}')


def uji_jangkar(rng, banyak=60000):
    """Bila p mengungguli jangkar dan A, maka 2-A1-A2 < 30 n/K, untuk salinan
    yang TIDAK seragam dan s sampai tau (juga K jauh lebih kecil dari bukti)."""
    lolos = 0
    besar = 0.0
    maks_kP = 0.0
    G = nx.path_graph(4)
    for _ in range(banyak):
        rho0, R = rng.choice([(1, 1), (1, 10), (Fr(1, 4), 100), (1, 1000)])
        d = data(G, 2, rho0, R, C=rng.choice([20, 200, 150000]))
        K, tau, n = d['K'], d['tau'], d['n']
        x = Fr(n, K)

        def nilai():
            u = rng.random()
            if u < .35:
                return 1 - Fr(rng.randrange(1, 1000), 1000) * x * rng.choice([1, 5, 30])
            if u < .7:
                return max(tau, Fr(int(1e9 * float(tau)**rng.random()), 10**9))
            return Fr(1)

        def salin():
            a = rng.choice([0, 1, K // 100, K // 2, K])
            return [(K - a, max(tau, nilai())), (a, max(tau, nilai()))]
        S1, S2 = salin(), salin()
        skala = rng.random()
        s = [max(tau, Fr(int(1e9 * float(tau)**(skala * rng.random())), 10**9)) for _ in range(n)]
        sub = dict(d, alt={k: d['alt'][k] for k in ('jangkar', 'A')})
        r = selisih(sub, S1, S2, s)
        if r['A'] > 0:
            N = sum(m * (1 + 0 * v) for m, v in S1) + sum(m * (1 - v / 2)**2 for m, v in S2) + sum((1 - v / 2)**2 for v in s)
            M = sum(m * v * v / 4 for m, v in S2) + sum(v * v / 4 for v in s)
            maks_kP = max(maks_kP, float((N / M - 1) * sum(v * v for v in s) / n))
        if min(r.values()) > 0:
            lolos += 1
            A1 = sum(m * v for m, v in S1) / K
            A2 = sum(m * v for m, v in S2) / K
            besar = max(besar, float((2 - A1 - A2) / x))
    print(f'jangkar: {banyak} titik, {lolos} lolos; (2-A1-A2)K/n terbesar {besar:.2f} (batas 30);'
          f' kappa*P/n terbesar {maks_kP:.2f} (batas 12)')


def uji_galat(rng, banyak=4000):
    G = nx.path_graph(4)
    buruk = 0.0
    for _ in range(banyak):
        d = data(G, 2, 1, 10)
        K, n = d['K'], d['n']
        lam = Fr(30 * n, K)
        a = Fr(rng.randrange(1001), 1000)
        g = lambda bag: rng.choice([[(K, 1 - lam * bag)], [(K - 1, Fr(1)), (1, max(d['tau'], 1 - K * lam * bag))]])
        S1, S2 = g(a), g(1 - a)
        s = [d['sig'] + d['D'] * Fr(rng.randrange(1001), 1000) for _ in range(n)]
        r = selisih(d, S1, S2, s)
        H0 = 2 * h0(Fr(1)) + 2 * h0(d['sig']); H1 = 2 * h1(Fr(1)) + 2 * h1(d['sig'])
        lin = {'A': H0 + d['eta'] - sum(map(h0, s)), 'B': sum(map(h1, s)) - H1 + d['eta']}
        for v in range(n):
            lin['L', v] = h1(s[v]) - h1(d['sig']) + d['eta'] / n
        for u, v in G.edges:
            lin['E', u, v] = h0(Fr(1)) + h0(d['sig']) + d['D'] - h0(s[u]) - h0(s[v])
        for k, L in lin.items():
            buruk = max(buruk, float(abs(r[k] - L) / (Fr(23, 2) * lam * n)))
    print(f'galat linearisasi / (11.5 Lambda n) terbesar {buruk:.3f}')


if __name__ == '__main__':
    rng = random.Random(11)
    uji_identitas()
    uji_ya_tidak(rng)
    uji_jangkar(rng)
    uji_galat(rng)
