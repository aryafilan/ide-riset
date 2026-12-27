"""L-005, Proposisi 9 dan 10: pembulatan acak solusi program linear.

Setiap bobot digeser w_j -> w_j - delta*g_j dengan g_j saling bebas berhukum p pada [0,1].
alpha = inf_p sup_{0<s<=2} P(D > 1-s)/s dengan D = g_j-g_k (masalah yang sama dengan Kalantarzadeh, Klein, Reis 2025).
Mode: cari (mencari p), atas (sertifikat rasional), bawah (sertifikat Fourier, kuadratur berbatas galat),
      lp (uji pada solusi program linear), semua = atas+bawah+lp.
"""
import json, os, random, sys
from fractions import Fraction as Q
import numpy as np
from scipy.optimize import linprog
DIR = os.path.dirname(os.path.abspath(__file__)); BERKAS = os.path.join(DIR, "hukum_pembulatan.json")

def T_ac(ac, M):
    N = len(ac); h = N*np.append(ac, 0); u = np.linspace(0, 1, N*M+1)
    hu = np.interp(u, np.arange(N+1)/N, h); d = (hu[1:]+hu[:-1])/2/(N*M)
    return np.append(np.cumsum(d[::-1])[::-1], 0)

def cari(N, benih, p=None, M=4, it=300):
    rng = np.random.default_rng(benih)
    if p is None: p = np.ones(N)/N+rng.random(N)*.3/N
    p = p/p.sum(); u = np.linspace(0, 1, N*M+1); B = np.array([T_ac(e, M) for e in np.eye(N)])
    def r(p):
        T = np.correlate(p, p, "full")[N-1:]@B
        return max((T[:-1]/(1-u[:-1])).max(), ((1-T)/(1+u)).max())
    best = r(p); tr = .3/N
    for _ in range(it):
        T = np.correlate(p, p, "full")[N-1:]@B; J = np.zeros((N, N))
        for k in range(N): J[k, :N-k] += p[k:]; J[k, k:] += p[:N-k]
        G = B.T@J
        s = linprog(np.r_[np.zeros(N), 1], np.r_[np.c_[G[:-1], -(1-u[:-1])], np.c_[-G, -(1+u)]], np.r_[-T[:-1], T-1],
                    np.r_[np.ones(N), 0][None], [0], bounds=[(max(-tr, -x), tr) for x in p]+[(0, None)])
        if s.x is None: break
        q = np.maximum(p+s.x[:N], 0); q /= q.sum(); z = r(q)
        if z < best-1e-9: p, best = q, z; tr *= 1.3
        else: tr *= .5
        if tr < 1e-8: break
    return best, p

def atas(berat, al):
    """Eksak: rapat tangga sebanding berat (bilangan bulat). T kuadratik per sel; periksa kedua syarat."""
    N = len(berat); S = sum(berat)
    h = [Q(N*sum(berat[i]*berat[i+k] for i in range(N-k)), S*S) for k in range(N)]+[Q(0)]
    T = [Q(0)]*(N+1)
    for k in range(N-1, -1, -1): T[k] = T[k+1]+(h[k]+h[k+1])/(2*N)
    assert T[0] == Q(1, 2)
    def minkuadrat(c0, c1, c2, L):      # min c0+c1 x+c2 x^2 pada [0,L]
        v = [c0, c0+c1*L+c2*L*L]
        if c2 > 0 and 0 < -c1/(2*c2) < L: v.append(c0-c1*c1/(4*c2))
        return min(v)
    ok = True
    for k in range(N):                  # u=k/N+x, T=T_k-h_k x-(h_{k+1}-h_k)N x^2/2
        u = Q(k, N); b = (h[k+1]-h[k])*N/2; L = Q(1, N)
        ok &= minkuadrat(al*(1-u)-T[k], -al+h[k], b, L) >= 0
        ok &= minkuadrat(al*(1+u)-1+T[k], al-h[k], -b, L) >= 0
    return ok

FREK = [(4.75, .1889), (10., .0488), (16.7, .014), (23.1, .0025), (30., .0021)]
def F(c, n=400000):
    """K(0)+2 int_0^1 [K'^+ c(1-u) - K'^- max(0,1-c(1+u))] du beserta batas galat titik tengah (Lipschitz)."""
    u = (np.arange(n)+.5)/n; dK = sum(-w*t*np.sin(t*u) for t, w in FREK)
    I = np.where(dK > 0, dK*c*(1-u), dK*np.maximum(0, 1-c*(1+u))).mean()
    W1 = sum(w*t for t, w in FREK); W2 = sum(w*t*t for t, w in FREK)
    return sum(w for _, w in FREK)+2*I, 2*(W2+W1)/(4*n)+1e-10
def bawah():
    a, b = .5, .6
    for _ in range(40):
        m = (a+b)/2; v, g = F(m)
        if v+g < 0: a = m
        else: b = m
    return a

def uji_lp(berat, al):
    from revisi_paling_sedikit import lp_poros, matriks, langgar
    rng = random.Random(5); g = np.random.default_rng(5); p = np.array(berat)/sum(berat); N = len(p)
    buruk = 0; tot = [0, 0]; lewat = 0
    for t in range(120):
        n = rng.randint(6, 12); d = rng.choice([.05, .1, .25, .5])
        w = [rng.uniform(-1, 1) for _ in range(n)]
        if t % 2: a = matriks(n, lambda i, j: w[j]-w[i]+(rng.uniform(-3, 3) if rng.random() < .3 else rng.uniform(-1, 1)))
        else: a = matriks(n, lambda i, j: rng.choice([-1, 1])*(1+d*rng.choice([0, .3, 1.05, 1.3])))
        x, L = lp_poros(a, 0); P = [(j, k) for j in range(1, n) for k in range(j+1, n) if abs(a[j][k]-a[0][k]+a[0][j]) <= 3+1e-6]
        if L < 1e-6: continue
        R = 4000; G = (g.choice(N, (R, n), p=p)+g.random((R, n)))/N; X = x-d*G; v = np.zeros(R)
        for j, k in P: v += abs(a[j][k]-(X[:, k]-X[:, j])) > 1+d+1e-7
        nol = [abs(a[0][j]-(X[:, j]-X[:, 0])).max() <= 1+d+1e-6 for j in range(n)]; assert all(nol)
        q = v.mean()/(L/d); buruk = max(buruk, q); lewat += 1
        amb = sum(abs(a[j][k]-x[k]+x[j]) > 1+d+1e-7 for j, k in P); tot[0] += amb; tot[1] += v.min()
        assert v.mean() <= al*L/d+4*v.std()/R**.5+1e-6
    print("lp: %d solusi, rerata pelanggaran/(LP/delta) terbesar %.4f; jumlah ambang %d, terbaik dari 4000 acak %d" % (lewat, buruk, *tot))

if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "semua"
    if mode == "cari":
        N = int(sys.argv[2]); b, p = min((cari(N, s) for s in range(4)), key=lambda z: z[0])
        z = [int(round(x*10**6)) for x in p]; json.dump(z, open(BERKAS, "w")); open(BERKAS, "a").write("\n"); print(N, b)
    else:
        z = json.load(open(BERKAS)); al = Q(sys.argv[2]) if len(sys.argv) > 2 else Q("0.5439")
        print("atas: alpha <=", float(al), atas(z, al)); print("bawah: alpha >= %.5f" % bawah()); uji_lp(z, float(al))
