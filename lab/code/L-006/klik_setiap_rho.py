"""Uji Teorema 20 (TOPSIS tegas, bobot sama, setiap rho>0). a=1/(1+rho). Kelompok V (K), B1 dan B2 (beta*K).
p=(1/2,0,1), F=(1,0,f), R=(0,r,1), J=(1/2,a+,0), pengisi=(1,1,1). Rancangan: separuh V di a, separuh di 1, B1 di 1, B2 di a.
Bagian 1: konstanta pada bukti. Bagian 2: pencarian kemenangan atas F,R,J pada c=0, tiga nilai s per kelompok, jarak ke rancangan.
Bagian 3: reduksi klik-k pada semua graf 4 titik; skor dari definisi CC; instance "tidak" hanya pencarian lokal."""
import numpy as np, itertools, networkx as nx
from scipy.optimize import minimize, brentq
C4 = [w+tuple(1-b for b in w) for w in ((0,0,0),(0,1,1),(1,0,1),(1,1,0))]; L = 6; CA = np.array(C4)
Zs = list(itertools.product((0, 1), repeat=L)); jauh = [z for z in Zs if min((np.array(z) != CA).sum(1)) >= 2]
ps = lambda m, y: (1-m)*y+m*y*y
def dasar(a):
    for be in range(1, 10**4):
        E1 = (1+a)/4+be*a; E2 = (1+a*a)/8+be*a*a; x = (1+2*be)/2-E1; m = x/(x+E2)
        rt = lambda t: (ps(m, t)+ps(m, a*t))/2
        if be*ps(m, a) > 1.05*(rt(1)-rt(.5)) and be > 1.05*rt(.5): break
    f = brentq(lambda f: be*(ps(m, a)-ps(m, a*f))-rt(1)+rt(.5), 0, 1); r = brentq(lambda r: be*ps(m, r)-rt(.5), 0, 1)
    return be, m, f, r
def cc(t, s, w): return (w*(1-s*t)**2).sum(-1)/((w*(1-s*t)**2).sum(-1)+(w*(s*t)**2).sum(-1))
def bagian1(a):
    be, m, f, r = dasar(a); n = 1+2*be
    A = lambda v, b, c: 1+v*v*(1+a*a)-v*(1+a)+be*(1+2*b*b-2*b)+be*(1+2*(a*c)**2-2*a*c)
    Ap, AF, AR = A(.5, 0, 1), A(1, 0, f), A(0, r, 1); M = np.linspace(m, 1-a*a*be/n, 2001)
    lF = ((1-M)/2+(1+a)*M/4)/((1-M)+(1+a)*M); lR = (Ap-lF*AF)/AR
    return be, m, f, r, (M*(lF-.25)).min(), lF.min(), lR.min()
def bagian2(a, rng, it=300):
    be, m, f, r = dasar(a); T = np.array([(.5, 0, 1), (1, 0, f), (0, r, 1), (.5, a, 0)]); w = np.array([1, be, be])
    def bongkar(q): p = np.abs(q[9:]).reshape(3, 3)+1e-9; return q[:9].reshape(3, 3), p/p.sum(1, keepdims=True)*w[:, None]
    def sk(q): s, p = bongkar(q); return np.array([cc(t[:, None]*np.ones((3, 3)), s, p) if False else (lambda N, M: N/(N+M))((p*(1-s*t[:, None])**2).sum(), (p*(s*t[:, None])**2).sum()) for t in T])
    def d(q): s, p = bongkar(q); return (p[0]*np.minimum(s[0]-a, 1-s[0])).sum()+(p[1]*(1-s[1])).sum()+(p[2]*(s[2]-a)).sum()
    best, jar = -9, 0
    for _ in range(it):
        q0 = np.r_[rng.uniform(a, 1, 9), rng.random(9)]; g = lambda z: (lambda v: 100*(v[0]-v[1:]-z[-1]))(sk(z[:-1]))
        o = minimize(lambda z: -100*z[-1], np.r_[q0, 0], method='SLSQP', bounds=[(a, 1)]*9+[(0, 1)]*9+[(None, None)], constraints={'type': 'ineq', 'fun': g}, options=dict(maxiter=400))
        v = sk(o.x[:-1]); v = (v[0]-v[1:]).min(); best = max(best, v)
        if v > -1e-9: jar = max(jar, d(o.x[:-1]))
    return best, jar
def kendala(G, k):
    for s in range(k):
        for z in jauh:
            v = np.zeros(k*L); v[s*L:(s+1)*L] = 2*np.array(z)-1; yield v, L-1
    for s, t in itertools.combinations(range(k), 2):
        for u, y in itertools.product(range(4), repeat=2):
            if not G.has_edge(u, y):
                v = np.zeros(k*L); v[s*L:(s+1)*L] = 2*CA[u]-1; v[t*L:(t+1)*L] = 2*CA[y]-1; yield v, 2*L-3
def reduksi(G, k, c, a):
    be, m, f, r = dasar(a); K = k*L; w = np.r_[np.ones(K), be*K, be*K]; half = np.r_[np.where(np.arange(K) % 2, 1., a), 1, a]
    bar = lambda v, x, y: np.r_[np.full(K, v), x, y]; p = bar(.5, 0, 1); mu = 2*cc(p, half, w)-1; T = [p]
    for buat, lo, hi in ((lambda x: bar(1, 0, x), 0, 1), (lambda x: bar(0, x, 1), 0, 1), (lambda x: bar(.5, x, 0), 0, 1)):
        T.append(buat(brentq(lambda x: cc(buat(x), half, w)-cc(p, half, w)+c/k, lo, hi)))
    T.append(np.ones(K+2)); P = lambda y: ps(mu, y); ga = lambda t: P(t)-P(a*t); t1 = .2; D = ga(.5)-ga(t1); t0 = brentq(lambda t: ga(t)-ga(.5)-D, .5, 1)
    for v, th in kendala(G, k):                              # jumlah psi: tetapan - D*persetujuan + geseran pada B1 (naik) atau B2 (turun)
        y = D*th-(v > 0).sum()*(P(a*t1)-P(a*.5))-(v < 0).sum()*(P(a*t0)-P(a*.5)+D)
        q = np.r_[np.where(v > 0, t1, np.where(v < 0, t0, .5)), 0, 1.]
        if y >= 0: q[K] = brentq(lambda x: be*K*P(x)-y, 0, 1)
        else: q[K+1] = brentq(lambda x: be*K*(P(a*x)-P(a))-y, 0, 1)
        T.append(q)
    T = np.array(T); return (lambda q: cc(p, q, w)-cc(T[1:], q, w)), K+2
if __name__ == '__main__':
    rng = np.random.default_rng(20)
    for rho in (.05, .25, 1, 4, 9, 19):
        a = 1/(1+rho); b = bagian1(a); print(f'rho={rho} beta={b[0]} mu*={b[1]:.4f} f={b[2]:.4f} r={b[3]:.4f} | min mu(lF-1/4)={b[4]:.4f} min lF={b[5]:.4f} min lR={b[6]:.4f} | c=0: sela, jarak/K = {bagian2(a, rng)}', flush=True)
    for rho in (.25, 1, 4, 9):
        a = 1/(1+rho)
        for c in (1e-3, 1e-4, 1e-5, 1e-6):
            ya = tidak = salah = 0; my = 9; mt = -9
            for k in (2, 3, 4):
                for G in [H for H in nx.graph_atlas_g() if H.number_of_nodes() == 4]:
                    fn, d = reduksi(G, k, c, a); K = k*L
                    kl = [t for t in itertools.permutations(range(4), k) if all(G.has_edge(x, y) for x, y in itertools.combinations(t, 2))]
                    titik = lambda us: np.r_[a+(1-a)*np.concatenate([C4[u] for u in us]), 1, a]
                    if kl: v = fn(titik(kl[0])).min(); ya += 1; my = min(my, v*k); salah += v <= 0; continue
                    tidak += 1; best = -9
                    if k == 2: best = max(fn(np.r_[a+(1-a)*np.array(z+y), 1, a]).min() for z in Zs for y in Zs)
                    for it in range(12):
                        q0 = titik(rng.integers(0, 4, k)); q0 = np.clip(q0+rng.normal(size=d)*rng.choice([.02, .15, .5])*(1-a), a, 1)
                        o = minimize(lambda z: -100*z[-1], np.r_[q0, fn(q0).min()], jac=lambda z: np.r_[np.zeros(d), -100], method='SLSQP', bounds=[(a, 1)]*d+[(None, None)],
                                     constraints={'type': 'ineq', 'fun': lambda z: 100*(fn(z[:-1])-z[-1])}, options=dict(maxiter=250))
                        best = max(best, fn(np.clip(o.x[:-1], a, 1)).min())
                    mt = max(mt, best*k); salah += best > 0
            print(f'rho={rho} c={c} | ya {ya}, k*sela terkecil {my:.2e} | tidak {tidak}, k*sela terbaik {mt:.2e} | pelanggaran {salah}', flush=True)
