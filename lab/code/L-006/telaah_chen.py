"""Telaah Teorema 14 (ditulis terpisah dari chen_sukar.py).
(a) konstanta pada bukti; (b) pencarian mendaki yang memaksimumkan jarak t ke {1/2,1} di antara titik yang memenuhi
semua syarat menang dalam bentuk homogen; (c) lawan terakhir yang diperbaiki: umpan harus kalah dari SEMUA alternatif asli.
Toleransi kendala jumlah d_jml dan toleransi sisi boleh tetapan (1e-4), hanya toleransi per titik yang 1/(1000n')."""
import numpy as np
from math import sqrt
e = lambda s: s/sqrt(3)+np.sqrt(1-2*s/3+s*s/3)-1
c3 = 1/sqrt(3)
def data(n, k, et=1e-3):
    n1 = n+1; S = (n+k)/2; E = n*e(.5)+k*(e(1.)-e(.5)); x = (n1*S*c3-.5*E+1.5*et)/(S*(E+n1)); return n1, S, E, x
s = np.linspace(.5, 1, 100001); l = e(.5)+(s-.5)*2*(e(1.)-e(.5)); h = np.sqrt(1-2*s/3+s*s/3)
print('e\'\' pada [1/2,1]:', (2/9/h**3).min().round(4), (2/9/h**3).max().round(4), '| min (l-e)/((t-1/2)(1-t)):', ((l-e(s))[1:-1]/((s-.5)*(1-s))[1:-1]).min().round(4))
xs = [(data(n, k)[3], n, k) for n in range(5, 400) for k in range(1, n+1)]; print('x terkecil/terbesar:', min(xs), max(xs))
print('min A+xS-1:', min(.5+x*(n+k)/2-1 for x, n, k in xs), '| min N_p - N lawan terakhir baru:', min(.5+x*(n+k)/2-1-.1*(n+k)/2 for x, n, k in xs))
rng = np.random.default_rng(3); worst = 0; wk = 0
for d_jml in (None, 1e-4):
    worst = wk = 0
    for n in (5, 6, 8, 12, 20, 40):
        for k in range(1, n+1, max(1, n//6)):
            n1, S, E, x = data(n, k); e2 = 1/(1000*n1); D = e2 if d_jml is None else d_jml
            psi = lambda t: (.5+x*t.sum(-1))*e(t).sum(-1)-n1*(c3-x)*t.sum(-1)
            dist = lambda t: np.minimum(abs(t-.5), abs(1-t)).sum(-1)
            for r in range(6):
                t = np.full(n, .5); t[:k] = 1.; t[-1] += 0; best = 0
                for it in range(3000):
                    T = np.repeat(t[None], 64, 0); a = rng.integers(0, n, 64); b = rng.integers(0, n, 64); z = rng.normal(size=64)*10**rng.uniform(-5, -.7, 64)
                    T[range(64), a] += z; T[range(64), b] -= z*rng.choice([1, 1, 0], 64); T = np.clip(T, .5-e2, 1+e2)
                    ok = (abs(T.sum(1)-S) < D) & (psi(T) > 0); q = np.where(ok, dist(T), -1); j = q.argmax()
                    if q[j] >= best: best = q[j]; t = T[j]
                worst = max(worst, best); kh = (t > .75).sum(); wk += kh != k
    print('toleransi jumlah', 'e2' if d_jml is None else d_jml, '| jarak terbesar ke {1/2,1}:', round(worst, 4), '(batas 0.1) | k berubah:', wk)
