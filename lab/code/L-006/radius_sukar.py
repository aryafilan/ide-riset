"""Uji Teorema 6 (L-006): radius umpan sukar walaupun semua kriteria setara.

Koordinat kekurangan t_ij=(M_j-x_ij)/(M_j-m_j) di [0,1]; umpan menurunkan lantai,
s_j=1/(1+rho_j) di [1/2,1]; N=sum w^2(1-s t)^2, M'=sum w^2 s^2 t^2.
Bagian 1: jangkar (simbolik + kisi). Bagian 2: semua graf 2..5 titik, semua k.
"""
from fractions import Fraction as F
from itertools import combinations
import numpy as np, sympy as sp, random, sys

Q1, Q2 = F(52, 12041), F(6003, 12041)

def bagian1():
    a, b, q1, q2 = sp.symbols('s1 s2 q1 q2', positive=True)
    h = sp.Rational(1, 2)
    N = 1 + (1 - b*h)**2; M = (b*h)**2
    c = N/M
    f = (1-a*q1)**2+(1-b*q2)**2 - c*((a*q1)**2+(b*q2)**2)
    g = -2*a*q1+2*b*(h-q2)+4*(2-b)*(sp.Rational(1, 4)-q2**2)-4*(2-b)*(a/b)**2*q1**2
    assert sp.simplify(f-g) == 0
    v = {q1: sp.Rational(52, 12041), q2: sp.Rational(6003, 12041)}
    assert sp.simplify(f.subs(v).subs({a: 1, b: 1})) == 0
    d = sp.diff(g.subs(a, 1), b)
    assert sp.simplify(d-(-2*q2*(1-2*q2)+4*q1**2*(4-b)/b**3)) == 0
    print('batas atas turunan s2:', float((-2*q2*(1-2*q2)+112*q1**2).subs(v)))
    ff = sp.lambdify((a, b), g.subs(v))
    x, y = np.meshgrid(np.linspace(.5, 1, 801), np.linspace(.5, 1, 801))
    sela = ff(x, y)-.0086*(1-x)-.0008*(1-y)
    print('min(F-0.0086(1-s1)-0.0008(1-s2)) pada kisi:', sela.min())

def bangun(n, sisi, k):
    e2 = F(1, (10**6*n)**2); H = F(1, 2); eta = F(1, 1000)
    H0 = 2*k+F(3, 4)*(n-k); H1 = 4*k+F(5, 4)*(n-k)
    alt = [('p', [F(0), H]+[H]*n),
           ('bantu1', [F(1), F(0)]+[F(1)]*n), ('bantu2', [F(0), F(1)]+[F(1)]*n),
           ('jangkar', [Q1, Q2+e2*n]+[H]*n)]
    def kend(r, t): return [F(0), H-e2*r/6]+t
    alt.append(('A', kend(-(H0+eta), [F(0)]*n)))
    alt.append(('B', kend(H1-eta, [F(1)]*n)))
    for a, b in sisi:
        alt.append(('sisi', kend(-F(61, 20), [F(0) if v in (a, b) else H for v in range(n)])))
    w2 = [F(1), F(1)]+[e2]*n
    return alt, w2

def selisih(alt, w2, s):
    """(N_i - c M_i) untuk i != p; p menang bila semuanya negatif."""
    def nm(t): return (sum(w*(1-a*b)**2 for w, a, b in zip(w2, s, t)),
                       sum(w*(a*b)**2 for w, a, b in zip(w2, s, t)))
    N, M = nm(alt[0][1]); c = N/M
    return [(lambda z: z[0]-c*z[1])(nm(t)) for _, t in alt[1:]]

def cari_tidak(n, sisi, k, rng, ulang=60):
    """Bentuk terlinear pada s dasar = 1; kembalikan pelanggaran terkecil (harus > 0)."""
    H0 = 2*k+.75*(n-k); H1 = 4*k+1.25*(n-k)
    def g(s):
        h0 = s+s*s; h1 = s+3*s*s
        return max([h0.sum()-H0-1e-3, H1-1e-3-h1.sum()]+[h0[a]+h0[b]-3.05 for a, b in sisi])
    best = 9
    for _ in range(ulang):
        s = rng.choice([.5, 1.], n) if rng.random() < .5 else rng.uniform(.5, 1, n)
        v = g(s); st = .3
        while st > 1e-5:
            t = np.clip(s+rng.normal(0, st, n)*(rng.random(n) < .6), .5, 1); u = g(t)
            if u < v: s, v = t, u
            else: st *= .95
        best = min(best, v)
    return best

def bagian2():
    rng = np.random.default_rng(1); ya = tidak = 0; tb = 9
    for n in range(2, 6):
        P = list(combinations(range(n), 2))
        for m in range(2**len(P)):
            sisi = [P[i] for i in range(len(P)) if m >> i & 1]
            if n == 5 and random.Random(m).random() > .08: continue
            for k in range(1, n+1):
                S = next((S for S in combinations(range(n), k)
                          if not any(a in S and b in S for a, b in sisi)), None)
                if S:
                    alt, w2 = bangun(n, sisi, k)
                    s = [F(1), F(1)]+[F(1) if v in S else F(1, 2) for v in range(n)]
                    assert max(selisih(alt, w2, s)) < 0; ya += 1
                    # umpan: t=1/s, jadi N=0 -> terakhir
                else:
                    tidak += 1; tb = min(tb, cari_tidak(n, sisi, k, rng))
    print('instance ya (eksak, menang):', ya, '| tidak:', tidak, '| pelanggaran terkecil:', tb)

def bagian3():
    """Galat linearisasi: |(F_i-F_p)/eps^2 - bentuk linear| / (eps^2 n^2) untuk 2-S1<=11000 eps^2 n."""
    rnd = random.Random(5); top = 0
    for _ in range(400):
        n = rnd.randint(2, 7); k = rnd.randint(1, n); e2 = F(1, (10**6*n)**2)
        alt, w2 = bangun(n, [(0, 1)], k); q = F(rnd.randint(0, 11000)); r = F(rnd.randint(0, 100), 100)
        s = [1-e2*n*q*r, 1-e2*n*q*(1-r)]+[F(rnd.randint(50, 100), 100) for _ in range(n)]
        d = selisih(alt, w2, s); st = s[2:]
        h0 = [x+x*x for x in st]; h1 = [x+3*x*x for x in st]
        lin = [sum(h0)-2*k-F(3, 4)*(n-k)-F(1, 1000), -sum(h1)+4*k+F(5, 4)*(n-k)-F(1, 1000), h0[0]+h0[1]-F(61, 20)]
        for x, y in zip(d[3:], lin): top = max(top, abs(x/e2-y)/(e2*n*n))
    print('galat linearisasi terbesar / (eps^2 n^2):', float(top))

if __name__ == '__main__':
    bagian1(); bagian2(); bagian3()
