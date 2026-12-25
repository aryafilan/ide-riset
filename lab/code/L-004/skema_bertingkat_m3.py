"""Skema bertingkat untuk m=3 (penyangkal Dugaan 5 pada L-004).

Profil (a,n,N). Parameter: d kelas C_3 dipakai langsung sejak taraf 1; s kelas C_3 'cepat';
t kelas C_2 'terbuka'. Titik di luar kelompok d memakai:
  cepat                : C1 | C1^C3 | C1^C3
  lain, kelas C2 di T  : C2 | C2    | C2^C3
  lain                 : C1 | C1^C2 | C1^C2^C3
Banyak kelas: k1=d+a+t, k2=d+a*s+t+a(n-t), k3=d+a*s+(N-d-s)(t+a(n-t)).
"""
import itertools, random
from fractions import Fraction as F
from math import sqrt

def hitung(a, n, N, d, s, t):
    lain = N - d - s
    if d == N: return (N, N, N)
    c2 = t + a * (n - t) if lain else 0
    tt = t if lain else 0
    pakai1 = a if (s or tt < n) else 0
    return d + pakai1 + tt, d + a * s + c2, d + a * s + lain * c2

def terbaik(a, n, N):
    return min((max(F(x, y) for x, y in zip(hitung(a, n, N, d, s, t), (a, n, N))), d, s, t)
               for d in range(N + 1) for s in range(N - d + 1) for t in range(n + 1))

def kelompok_lama(a, n, N):
    """Skema kelompok Teorema 6 (s1,s2,s3), pencarian lengkap."""
    b = None
    for s1 in range(N + 1):
        for s2 in range(N - s1 + 1):
            s3 = N - s1 - s2
            r = max(F(s1 + a * (s2 > 0) + n * (s3 > 0), a), F(s1 + a * s2 + n * (s3 > 0), n), F(s1 + a * s2 + n * s3, N))
            b = r if b is None else min(b, r)
    return b

def bangun(a, n, N, d, s, t):
    """Bangun pada V=[a]x[n]x[N], periksa sah, tersarang, dan banyak kelas."""
    V = list(itertools.product(range(a), range(n), range(N)))
    def w(p):
        x, y, z = p
        if z < d: return (('3', z),) * 3
        if z < d + s: return (('1', x), ('13', x, z), ('13', x, z))
        if y < t: return (('2', y), ('2', y), ('23', y, z))
        return (('1', x), ('12', x, y), ('123', x, y, z))
    c = {p: w(p) for p in V}
    for j in range(3):
        for p, q in itertools.combinations(V, 2):
            if c[p][j] == c[q][j]:
                assert any(p[i] == q[i] for i in range(j, 3))
                assert j == 0 or c[p][j-1] == c[q][j-1]
    k = tuple(len({c[p][j] for p in V}) for j in range(3))
    assert k == hitung(a, n, N, d, s, t), (k, hitung(a, n, N, d, s, t))

def batas_c(a, y):
    """n=y*sqrt(N): akar terkecil (a-cy)(y-(a-1)c)=c bila c<=y/a; selain itu ay/(y^2+a)."""
    c0 = a * y / (y * y + a)
    if c0 >= y / a: return c0, c0
    A, B, C = y * (a - 1), -(y * y + a * (a - 1) + 1), a * y
    return (-B - sqrt(B * B - 4 * A * C)) / (2 * A), c0

if __name__ == '__main__':
    rng = random.Random(1); u = 0
    for _ in range(400):
        a = rng.randint(2, 3); n = rng.randint(a, 5); N = rng.randint(n, 7); d = rng.randint(0, N); s = rng.randint(0, N - d)
        bangun(a, n, N, d, s, rng.randint(0, n)); u += 1
    print('bangun langsung:', u, 'kasus cocok')
    for p in [(2,3,3),(2,2,3),(2,3,4),(2,2,4),(2,3,5),(3,3,4),(2,4,8),(2,5,8),(2,6,9),(2,7,12),(2,10,25)]:
        print(p, 'bertingkat', *map(str, terbaik(*p)), '| kelompok', kelompok_lama(*p), '| batas bawah', F(p[2]) / (p[0] + F(p[1], p[0]) - 1 + F(p[2], p[1]) - 1))
    for e in (2, 4, 6, 8):
        q = 10 ** e; a, n, N = 2, 2 * q, q * q; c = (7 - sqrt(17)) / 4
        t = int(2 * c * q); s = int(c * q * q); k = hitung(a, n, N, 0, s, t)
        print('N=1e%d' % (2 * e), 'rasio/sqrt N =', float(max(F(k[0], a), F(k[1], n), F(k[2], N)) / q), 'limit', c, 'kelompok 1, batas bawah 2/3')
    for a in range(2, 8):
        r, y = max((lambda z: (z[0] / z[1], y))(batas_c(a, y)) for y in (i / 2000 for i in range(200, 60000)))
        print('a=%d' % a, 'nisbah terbesar terhadap Phi', round(r, 5), 'pada y=', y)
