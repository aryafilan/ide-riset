"""Telaah Teorema 11 dengan kode terpisah: pencarian mendaki yang MEMAKSIMUMKAN
besaran yang dibatasi bukti. Presisi 60 angka, N dan M' dihitung dari definisi.
Salinan dasar dibagi menjadi tiga kelompok, jadi tidak seragam."""
import random
from mpmath import mp, mpf
mp.dps = 60


def bangun(n, sisi, k, rho0, R, C):
    sg, ta = 1/(1+mpf(rho0)), 1/(1+mpf(R)); D = 1-sg
    K = int(C*n**3/D**2)+1; z = 1/mpf(int(90/ta**3)+1); h = mpf(1)/2
    q1 = z*(3-z)/(2*(1+z*z)); q2 = h-z*(1+3*z)/(2*(1+z*z)); et = D*D/200
    f0 = lambda s: s+s*s
    f1 = lambda s: s+3*s*s
    H0, H1 = k*2+(n-k)*f0(sg), k*4+(n-k)*f1(sg)
    alt = [('J', q1, q2+z*n/K, [h]*n), ('A', 0, h+(H0+et)/(6*K), [0]*n), ('B', 0, h-(H1-et)/(6*K), [1]*n)]
    alt += [('L', 0, h-(f1(sg)-et/n)/(6*K), [1 if u == v else h for u in range(n)]) for v in range(n)]
    alt += [('E', 0, h+(2+f0(sg)+D)/(6*K), [0 if u in e else h for u in range(n)]) for e in sisi]
    return dict(n=n, K=K, ta=ta, sg=sg, D=D, alt=alt)


def nm(g, s, a, b, t):
    N = sum(m*((1-x*a)**2+(1-y*b)**2) for m, x, y in g)+sum((1-x*u)**2 for x, u in zip(s, t))
    M = sum(m*((x*a)**2+(y*b)**2) for m, x, y in g)+sum((x*u)**2 for x, u in zip(s, t))
    return N, M


def sela(d, g, s, hanya=None):
    h = mpf(1)/2
    N, M = nm(g, s, 0, h, [h]*d['n']); c = N/M
    out = []
    for nama, a, b, t in d['alt']:
        if hanya is None or nama in hanya:
            X, Y = nm(g, s, a, b, t); out.append(c*Y-X)
    return min(out), (c-1)


def daki(d, mode, rng, langkah):
    """mode 'jangkar': maks (2-A1-A2)K/n dengan J dan A dikalahkan.
       mode 'kP'     : maks kappa*P/n dengan A dikalahkan.
       mode 'tidak'  : maks sela terkecil atas SEMUA kendala, salinan bebas."""
    n, K, ta = d['n'], d['K'], d['ta']; x = mpf(n)/K
    bg = [K-2*(K//3), K//3, K//3]
    # peubah: 1-s salinan (skala log) dan s titik
    def nilai(v):
        g = [(bg[i], max(ta, 1-v[2*i]), max(ta, 1-v[2*i+1])) for i in range(3)]
        s = [min(mpf(1), max(ta, y)) for y in v[6:]]
        if mode == 'tidak':
            return sela(d, g, s)[0]
        m, kp = sela(d, g, s, ('J', 'A') if mode == 'jangkar' else ('A',))
        if m <= 0: return None
        if mode == 'kP': return kp*sum(y*y for y in s)/n
        return (2*K-sum(a*(b+c) for a, b, c in g))/K/x
    b0 = [mpf(0)]*6 if mode != 'kP' else [mpf(rng.random()) for _ in range(6)]
    v = b0+[max(ta, d['sg']*mpf(rng.random())) if mode != 'tidak' else d['sg']+d['D']*mpf(rng.random()) for _ in range(n)]
    f = nilai(v)
    if f is None:
        v = b0+[ta]*n; f = nilai(v)
    if f is None: return None
    for _ in range(langkah):
        w = list(v); i = rng.randrange(6+n)
        if i < 6:
            w[i] = rng.choice([mpf(0), abs(w[i]+x*mpf(rng.gauss(0, 1))*10**rng.uniform(-2, 1.5)), mpf(rng.random())*(1-ta), abs(w[i]*mpf(rng.uniform(.5, 1.5)))])
        else:
            w[i] = min(mpf(1), max(ta, w[i]+mpf(rng.gauss(0, 1))*mpf(10)**rng.uniform(-4, 0)))
        e = nilai(w)
        if e is not None and e > f: v, f = w, e
    return f


if __name__ == '__main__':
    rng = random.Random(2812)
    segi3, lint = [(0, 1), (1, 2), (0, 2)], [(0, 1), (1, 2), (2, 3)]
    for rho0, R in ((1, 1), (.25, 20), (1, 1000), (3, 10**5)):
        for C in (20, 150000):
            d = bangun(4, lint, 2, rho0, R, C)
            j = [daki(d, 'jangkar', rng, 1500) for _ in range(4)]; p = [daki(d, 'kP', rng, 1500) for _ in range(4)]
            print(f'rho0={rho0} R={R} C={C}: jangkar maks {float(max(y for y in j if y is not None)):.3f} (30); kappa P/n maks {float(max(y for y in p if y is not None)):.3f} (12)', flush=True)
    for n, sisi, k in ((3, segi3, 2), (4, lint, 3), (4, segi3, 3), (4, segi3+[(0, 3), (1, 3), (2, 3)], 2)):
        for rho0, R in ((1, 1), (1, 1000), (.25, 20)):
            d = bangun(n, sisi, k, rho0, R, 150000)
            t = max(daki(d, 'tidak', rng, 1500) for _ in range(4))
            print(f'tidak n={n} k={k} |E|={len(sisi)} rho0={rho0} R={R}: sela terbaik/D^2 {float(t/d["D"]**2):.4f}', flush=True)
            assert t <= 0
