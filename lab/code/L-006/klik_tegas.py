"""Uji Teorema 17' (fuzzy baku, domain [0,U], U=inf atau 3) dan Teorema 19 (TOPSIS tegas, rho=1) dari klik-k pada graf 4 titik.
Kode berimbang L=6, jarak 4. Skor dari definisi CC. Peubah: s_V, rerata B (dan B2 pada versi tegas); instance "tidak" hanya diuji dengan pencarian lokal."""
import numpy as np, itertools, networkx as nx, sys
from scipy.optimize import minimize, brentq
C4 = [w+tuple(1-b for b in w) for w in ((0,0,0),(0,1,1),(1,0,1),(1,1,0))]; L = 6; CA = np.array(C4)
Zs = list(itertools.product((0, 1), repeat=L)); jauh = [z for z in Zs if min((np.array(z) != CA).sum(1)) >= 2]
c3 = 3**-.5; e = lambda s: s*c3+np.sqrt(1-2*s/3+s*s/3)-1
def kendala(G, k):                                          # (tanda per kriteria V: 1 bila z=1, -1 bila z=0, 0 bila bebas; ambang)
    for s in range(k):
        for z in jauh:
            v = np.zeros(k*L); v[s*L:(s+1)*L] = 2*np.array(z)-1; yield v, L-1
    for s, t in itertools.combinations(range(k), 2):
        for u, w in itertools.product(range(4), repeat=2):
            if not G.has_edge(u, w):
                v = np.zeros(k*L); v[s*L:(s+1)*L] = 2*CA[u]-1; v[t*L:(t+1)*L] = 2*CA[w]-1; yield v, 2*L-3
def fuzzy(G, k, c, a):                                      # n'=2K, tanpa kelompok Z
    K = k*L; n = 2*K; S = (1+a)*K/2; Es = K*(e(a)+e(1.))/2; x = (n*c3*S+c*L*n)/((S+K)*Es+n*S); g = .15; R = []
    def baris(al, h):                                        # sum al*s + h*S_B/K < 0
        q = g/max(abs(al).max(), abs(h)/K); R.append(np.r_[x+q*al, x+q*h/K])
    baris(np.ones(K), -(S+c*L)); baris(-np.ones(K), S-c*L)
    for v, th in kendala(G, k):                              # persetujuan: b=(s-a)/(1-a)
        al = v/(1-a); baris(al, (v < 0).sum()-a*al.sum()-th)
    R = np.array(R); assert R.min() >= 0 and R.max() <= 1
    def f(q):
        s = q[:K]; Np = x*(s.sum()+K*q[K]); NF = c3*s.sum()+x*K*q[K]
        return np.r_[Np/n-NF/(n+e(s).sum()), Np/n-(R[:, :K]@s+K*R[:, K]*q[K])/n, Np/n-q[K]/4]
    return f, K+1
def tegas(G, k, c, a):                                      # n'=21K, B1 dan B2 masing-masing 10K
    K = k*L; w = np.r_[np.ones(K), 10*K, 10*K]; n = w.sum(); half = np.r_[np.arange(K) % 2, 1, 1]*(1-a)+a
    cc = lambda t, s: (lambda N, M: N/(N+M))((w*(1-s*t)**2).sum(-1), (w*(s*t)**2).sum(-1))
    baris = lambda v, u, x: np.r_[np.full(K, v), u, x]
    p = baris(.5, 0, .8); mu = 2*cc(p, half)-1; ps = lambda y: (1-mu)*y+mu*y*y; T = [p]
    for v, u in ((1, .125), (0, .157), (.5, .05)):
        T.append(baris(v, u, brentq(lambda x: cc(baris(v, u, x), half)-cc(p, half)+c/k, 0, 1)))
    T += [np.ones(K+2), np.r_[np.ones(K+1), 0]]              # pengisi supaya t=0 dan t=1 muncul
    ga = lambda t: ps(t)-ps(a*t); t1 = .2; D = ga(.5)-ga(t1); t0 = brentq(lambda t: ga(t)-ga(.5)-D, .5, 1)
    for v, th in kendala(G, k):
        y = D*th-(v > 0).sum()*(ps(a*t1)-ps(a*.5))-(v < 0).sum()*(ps(a*t0)-ps(a*.5)+D)
        x = brentq(lambda x: 10*K*(ps(x)-ps(.8))-y, 0, 1); T.append(np.r_[np.where(v > 0, t1, np.where(v < 0, t0, .5)), 0, x])
    T = np.array(T); assert T.min() >= 0 and T.max() <= 1
    return (lambda q: cc(p, q)-cc(T[1:], q)), K+2
rng = np.random.default_rng(12)
for nama, bangun, a in (('fuzzy U=inf', fuzzy, 1e-6), ('fuzzy U=3', fuzzy, 1/3), ('tegas rho=1', tegas, .5), ('tegas rho=1/4', tegas, .8)):
    for c in ((.02, .001, .0001) if 'fuzzy' in nama else (.001, 1e-4, 3e-5, 1e-5, 1e-6)):
        ya = tidak = salah = 0; my = 9; mt = mb = -9
        for k in (2, 3, 4):
            for G in [H for H in nx.graph_atlas_g() if H.number_of_nodes() == 4]:
                f, d = bangun(G, k, c, a); K = k*L
                kl = [t for t in itertools.permutations(range(4), k) if all(G.has_edge(x, y) for x, y in itertools.combinations(t, 2))]
                titik = lambda us: np.r_[a+(1-a)*np.concatenate([C4[u] for u in us]), np.ones(d-K)]
                if kl: v = f(titik(kl[0])).min(); ya += 1; my = min(my, v*k); salah += v <= 0; continue
                tidak += 1; best = -9
                if k == 2: mb = max(mb, k*max(f(np.r_[a+(1-a)*np.array(z+y), np.ones(d-K)]).min() for z in Zs for y in Zs))
                for it in range(25):
                    q0 = titik(rng.integers(0, 4, k)); q0 = np.clip(q0+rng.normal(size=d)*rng.choice([.02, .15, .5]), a, 1)
                    r = minimize(lambda z: -100*z[-1], np.r_[q0, f(q0).min()], jac=lambda z: np.r_[np.zeros(d), -100], method='SLSQP', bounds=[(a, 1)]*d+[(None, None)],
                                 constraints={'type': 'ineq', 'fun': lambda z: 100*(f(z[:-1])-z[-1])}, options=dict(maxiter=250))
                    best = max(best, f(np.clip(r.x[:-1], a, 1)).min())
                mt = max(mt, best*k); salah += best > 0
        print(f'{nama} c={c} | ya {ya}, k*sela terkecil {my:.2e} | tidak {tidak}, k*sela terbaik {mt:.2e} | biner k=2 terbaik {mb:.2e} | pelanggaran {salah}', flush=True)
