"""Uji Teorema 17 (klik-k -> kemenangan bersela, domain [0,2], jadi s_j di [1/2,1]). Kode berimbang L=6, jarak 4, N=4 titik.
Kelompok: V (kL kriteria bit), B dan Z (masing-masing K=kL; hanya jumlahnya berpengaruh). Skor dihitung dari definisi CC."""
import numpy as np, itertools, networkx as nx
from scipy.optimize import minimize
C = [w+tuple(1-b for b in w) for w in ((0,0,0),(0,1,1),(1,0,1),(1,1,0))]; L = 6
Zs = list(itertools.product((0, 1), repeat=L)); C_ = np.array(C)
jauh = [z for z in Zs if min((np.array(z) != C_).sum(1)) >= 2]
c3 = 3**-.5; e = lambda s: s*c3+np.sqrt(1-2*s/3+s*s/3)-1
def bangun(G, k, c=.02):
    K = k*L; n1 = 3*K; Es = K*(e(.5)+e(1.))/2; mar = c*L*n1          # Psi* = c L n'
    x = (n1*c3*.75*K+mar)/(2.25*K*Es+n1*.75*K); g = .15; rows = []   # baris: nilai lawan tegas (V, B, Z)
    def kendala(a, konst):                                           # sum a_v s_v + konst*(S_B/K) < 0  <=> p mengungguli
        q = g/max(abs(a).max(), abs(konst)/K); rows.append(np.r_[x+q*a, x+q*konst/K, x])
    def setuju(slot, z):                                             # persetujuan bit: sum_{1} b + sum_{0} (1-b), b=2s-1
        a = np.zeros(K); z = np.array(z); a[slot*L:(slot+1)*L] = np.where(z == 1, 2, -2); return a, np.where(z == 1, -1, 2).sum()
    tol = c*L
    kendala(np.ones(K), -(.75*K+tol)); kendala(-np.ones(K), .75*K-tol)
    rows.append(np.r_[np.full(K, x), x-g/2, x+g/2*(2-2*c/k)])         # S_B > (2-2c/k) S_Z
    for s in range(k):
        for z in jauh: a, h = setuju(s, z); kendala(a, h-(L-1))       # persetujuan < L-1, codeword <= L-2
    for s, t in itertools.combinations(range(k), 2):
        for u in range(4):
            for v in range(4):
                if u == v or not G.has_edge(u, v):
                    a, h = setuju(s, C[u]); a2, h2 = setuju(t, C[v]); kendala(a+a2, h+h2-(2*L-3))
    return K, n1, x, np.array(rows)
def fungsi(dat):
    K, n1, x, R = dat; assert R.min() >= 0 and R.max() <= 1, (R.min(), R.max())
    A = np.c_[R[:, :K], R[:, K]*K, R[:, K+1]*K]                       # peubah: s_V, rerata B, rerata Z
    def f(q):
        s = q[:K]; Np = x*(s.sum()+K*q[K]+K*q[K+1]); NF = c3*s.sum()+x*K*(q[K]+q[K+1])
        return np.r_[Np/n1-NF/(n1+e(s).sum()), Np/n1-A@q/n1, Np/n1-q[K]/6, Np/n1-q[K+1]/6]   # pengisi: 1 pada separuh B atau separuh Z
    return f
import sys
CC = float(sys.argv[1]) if len(sys.argv) > 1 else .001                  # tetapan c pada bukti
rng = np.random.default_rng(17); ya = tidak = 0; my = 9; mt = -9; salah = 0; biner = 0; mb = -9
for k in (2, 3, 4):
    for G in [H for H in nx.graph_atlas_g() if H.number_of_nodes() == 4]:
        dat = bangun(G, k, CC); f = fungsi(dat); K = dat[0]
        kl = [t for t in itertools.permutations(range(4), k) if all(G.has_edge(a, b) for a, b in itertools.combinations(t, 2))]
        if kl:
            q = np.r_[(1+np.concatenate([C[u] for u in kl[0]]))/2, 1, .5]; v = f(q).min()*k; ya += 1; my = min(my, v); salah += v <= 0; continue
        tidak += 1; best = -9
        if k == 2:                                                    # semua penetapan biner
            for z in Zs:
                for z2 in Zs: best = max(best, f(np.r_[(1+np.array(z+z2))/2, 1, .5]).min()); biner += 1
            mb = max(mb, best*k)
        for _ in range(40):
            q0 = np.r_[(1+np.concatenate([C[u] for u in rng.integers(0, 4, k)]))/2, 1, .5]; q0[:K] = np.clip(q0[:K]+rng.normal(size=K)*rng.choice([.02, .15]), .5, 1)
            r = minimize(lambda z: -100*z[-1], np.r_[q0, f(q0).min()], jac=lambda z: np.r_[np.zeros(K+2), -100], method='SLSQP', bounds=[(.5, 1)]*(K+2)+[(None, None)],
                         constraints={'type': 'ineq', 'fun': lambda z: 100*(f(z[:-1])-z[-1])}, options=dict(maxiter=200))
            best = max(best, f(np.clip(r.x[:-1], .5, 1)).min())
        mt = max(mt, best*k); salah += best > 0
print(f'c={CC} | ya {ya}, k*sela terkecil {my:.2e} | tidak {tidak}, k*sela terbaik {mt:.2e} | biner diperiksa {biner}, terbaik {mb:.2e} | pelanggaran {salah}')
