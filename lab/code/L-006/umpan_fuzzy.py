"""Uji Teorema 12: alternatif yang dapat dimenangkan pada fuzzy TOPSIS segitiga
(r=3 koordinat per kriteria, rentang [l,u] bersama, jarak Euclides, min-maks)."""
import sys
from fractions import Fraction as Fr
import numpy as np
from scipy.optimize import linprog


def lp(T1, T2, R, p, tanda):
    """maks sela g: sum b(T1_i-T1_p) + tanda*a(T2_i-T2_p) >= g; tanda=-1: b>=2Ra."""
    m, n = T1.shape
    A = [np.r_[-(T1[i]-T1[p]), -tanda*(T2[i]-T2[p]), 1] for i in range(m) if i != p]
    b = [0]*(m-1)
    if tanda < 0:
        for j in range(n):
            v = np.zeros(2*n+1); v[j] = -1; v[n+j] = 2*R[j]; A.append(v); b.append(0)
    s = linprog(np.r_[np.zeros(2*n), -1], A_ub=np.array(A), b_ub=b, bounds=[(0, 1)]*(2*n)+[(None, None)], method='highs')
    return -s.fun, s.x[:n], s.x[n:2*n]


def menang_eksak(X, w, l, u, p):
    m, n, _ = X.shape; r = []
    for i in range(m):
        N = sum((Fr(w[j])*(int(x)-l[j])/(u[j]-l[j]))**2 for j in range(n) for x in X[i, j])
        M = sum((Fr(w[j])*(u[j]-int(x))/(u[j]-l[j]))**2 for j in range(n) for x in X[i, j])
        r.append((N, M))
    return all(r[p][0]*r[i][1] > r[i][0]*r[p][1] for i in range(m) if i != p)


def main(benih, data=150, titik=2000):
    rng = np.random.default_rng(benih)
    hit = dict(alt=0, i=0, ii=0, hanya_i=0, hanya_ii=0, konstruksi=0, gagal=0, acak=0, langgar=0)
    for _ in range(data):
        m, n = rng.integers(2, 8), rng.integers(1, 4)
        X = np.sort(rng.integers(0, 13, (m, n, 3)), axis=2)
        M, mi = X.max((0, 2)), X.min((0, 2)); R = M-mi
        if (R == 0).any(): continue
        w = [Fr(int(x), 7) for x in rng.integers(1, 15, n)]; wf = np.array([float(x) for x in w])
        t = (M[None, :, None]-X).astype(float); T1, T2 = t.sum(2), (t**2).sum(2)
        bisa = []
        for p in range(m):
            hit['alt'] += 1; ok = []
            for tanda in (1, -1):
                g, b, a = lp(T1, T2, R, p, tanda); ok.append(g > 1e-7)
                if g <= 1e-7: continue
                kecil = g/(1+100*(T1.sum()+T2.sum()))
                a = a+kecil; b = b+(2*R*kecil if tanda < 0 else 0)
                berhasil = False
                for e in range(2, 40):
                    lebar = [Fr(float(10.0**e*wf[j]/np.sqrt(a[j]))).limit_denominator(10**6) for j in range(n)]
                    geser = [Fr(float(b[j]/(2*a[j]))).limit_denominator(10**9) for j in range(n)]
                    if tanda > 0:
                        u = [int(M[j])+geser[j] for j in range(n)]; l = [u[j]-lebar[j] for j in range(n)]
                    else:
                        l = [min(Fr(int(mi[j])), int(M[j])-geser[j]) for j in range(n)]; u = [l[j]+lebar[j] for j in range(n)]
                    if all(l[j] <= mi[j] and u[j] >= M[j] for j in range(n)) and menang_eksak(X, w, l, u, p):
                        berhasil = True; break
                hit['konstruksi'] += 1; hit['gagal'] += not berhasil
            hit['i'] += ok[0]; hit['ii'] += ok[1]
            hit['hanya_i'] += ok[0] and not ok[1]; hit['hanya_ii'] += ok[1] and not ok[0]
            bisa.append(ok[0] or ok[1])
        # rentang acak -> pemenang harus lolos salah satu LP
        for _ in range(titik):
            l = mi-R*rng.choice([0, 1], n)*10**rng.uniform(-2, 3, n); u = M+R*rng.choice([0, 1], n)*10**rng.uniform(-2, 3, n)
            s = (X-l[None, :, None])/(u-l)[None, :, None]*wf[None, :, None]; q = (u[None, :, None]-X)/(u-l)[None, :, None]*wf[None, :, None]
            N, Q = (s**2).sum((1, 2)), (q**2).sum((1, 2)); c = N/(N+Q); o = np.argsort(-c)
            if c[o[0]]-c[o[1]] > 1e-9:
                hit['acak'] += 1; hit['langgar'] += not bisa[o[0]]
    print(benih, hit)


if __name__ == '__main__':
    # contoh kecil: satu kriteria, pusat sama, sebaran berbeda
    X = np.array([[[5, 5, 5]], [[0, 5, 10]]]); w = [1]
    for l, u in ((0, 10), (-1, 10), (0, 11)):
        print('contoh', (l, u), 'tegas menang:', menang_eksak(X, w, [Fr(l)], [Fr(u)], 0), '| lebar menang:', menang_eksak(X, w, [Fr(l)], [Fr(u)], 1))
    for b in map(int, sys.argv[1:] or ['1', '2']): main(b)
