"""Uji Teorema 10 (L-004): harga per profil dibanding Phi = N/(n1 + sum(n_j/n_{j-1} - 1)).
Pemakaian: python3 profil_terarah.py [cari|banyak|bawah|teo9]
Semua hitungan memakai bilangan bulat dan Fraction, kecuali pencacahan profil."""
import sys, random, itertools, math
from fractions import Fraction as F
random.seed(20261226)

def D(n): return n[0] + sum(F(b, a) - 1 for a, b in zip(n, n[1:]))
def Phi(n): return F(n[-1]) / D(n)

def muat(n, I, U):
    """Apakah skema dengan himpunan kelompok I (indeks 1..m) mencapai rasio U? s_i bulat."""
    m = len(n); x = [1] + list(n)            # x[i-1] = chi_{i-1}, chi_0 = 1
    cap = [None]*(m+2)
    for l in range(1, m+1):
        cap[l] = U*n[l-1] - sum(x[i-1] for i in I if i > l)
        if cap[l] < 0: return False
    M = [None]*(m+2); M[m] = cap[m]
    for l in range(m-1, 0, -1): M[l] = min(cap[l], M[l+1])
    pakai = 0; tot = 0
    for i in I:                               # kelompok awal paling murah: isi serakah
        s = (M[i]-pakai)//x[i-1]
        if s > 0: tot += s; pakai += s*x[i-1]
    return tot >= n[-1]

def atas(n, I):
    lo, hi = F(1), F(n[-1])
    if muat(n, I, lo): return lo
    for _ in range(60):
        if hi/lo < F(100001, 100000): break
        mid = F(math.isqrt(int(lo*hi*2**40)), 2**20)
        if mid <= lo or mid >= hi: mid = (lo+hi)/2
        if muat(n, I, mid): hi = mid
        else: lo = mid
    return hi

def skema(n):
    """Kandidat I: semua himpunan bagian bila m<=6, selain itu ruas awal + satu (seperti bukti)."""
    m = len(n)
    if m <= 6: K = [c for r in range(1, m+1) for c in itertools.combinations(range(1, m+1), r)]
    else: K = [tuple(range(1, p+1))+((q,) if q > p else ()) for p in range(1, m+1) for q in range(p, m+1)]
    return min(atas(n, I) for I in K)

def kelompok(n, d):
    """Pengelompokan: nilai teratas tiap kelompok."""
    t = []; awal = None
    for v in n:
        if awal is None or v > (1+d)*awal: t.append(v); awal = v
        else: t[-1] = v
    return t

def acak(m, L):
    e = sorted(random.random() for _ in range(m-1))
    return sorted(max(2, int(10**(L*x))) for x in e)+[10**L]

def geser(n, L):
    n = n[:]; i = random.randrange(len(n)-1)
    n[i] = max(2, min(n[-1], int(n[i]*math.exp(random.gauss(0, random.choice([.05, .5, 3])))) )) if n[i] < 10**15 else \
           max(2, min(n[-1], n[i]*int(1000*math.exp(random.gauss(0, random.choice([.05, .5, 3]))))//1000))
    return sorted(n)

mode = sys.argv[1] if len(sys.argv) > 1 else 'cari'
if mode == 'cari':
    for L in (4, 8, 16, 32):
        for m in (3, 4, 5):
            best = (0, None)
            for _ in range(6):
                n = acak(m, L); v = skema(n)/Phi(n)
                for _ in range(150 if m < 5 else 70):
                    c = geser(n, L); w = skema(c)/Phi(c)
                    if w >= v: n, v = c, w
                if v > best[0]: best = (v, n)
            n = best[1]
            print(f'N=1e{L} m={m} nisbah terbesar {float(best[0]):.4f} Phi={float(Phi(n)):.4g} profil={["%.3g"%z for z in n]}', flush=True)
elif mode == 'banyak':                        # banyak taraf, jalur bukti
    for L in (12, 24, 48):
        for m in (8, 15, 30):
            w = max((float(skema(n)/Phi(n)) for n in (acak(m, L) for _ in range(25))))
            print(f'N=1e{L} m={m} nisbah terbesar {w:.4f}', flush=True)
elif mode == 'bawah':                         # langkah batas bawah
    for d in (F(1), F(1, 2), F(1, 5)):
        Kp = 2*(1+d)/d; B = math.ceil(Kp*Kp+2*Kp); g = 0; ng = 0; add = 0
        for _ in range(4000):
            L = random.choice([4, 8, 20]); n = acak(random.randint(2, 40), L)
            t = kelompok(n, d)
            assert D(n) <= D(t) <= (1+d)*D(n), (n, t)
            assert all(t[i+2] > (1+d)*t[i] for i in range(len(t)-2))
            kecil = [v for v in t if v < B]; r = kecil[-1:]+[v for v in t if v >= B]
            assert D(r) <= D(t)+B
            for l in range(len(r)-1):
                q = r[l:-1]; S = sum(F(1, v) for v in q)
                assert S*S-sum(F(1, v*v) for v in q) <= F(1, r[l]), (r, l)
            ng += 1
        print('d', d, 'B', B, 'profil lolos', ng)
elif mode == 'teo9':
    for L in (12, 48, 96):
        N = 10**L; o = []
        for m in (1, 2, 3, 5, 10, 20, int(L*2.3), 3*L*2):
            o.append(round(float(N/(1+m*(N**(1/m)-1))/N*math.log(N)), 4))
        print(L, 'T_m ln N/N', o)
