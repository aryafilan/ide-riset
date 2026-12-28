"""Uji Teorema 16: skema hampiran untuk kemenangan bersela pada fuzzy TOPSIS baku. Semua alternatif (termasuk p) segitiga acak,
bobot sangat timpang (w_j ~ j^-1.5 atau sama). Bandingkan: batas atas LP, sela setelah pembulatan terbaik, batas Hoeffding."""
import numpy as np, itertools
from scipy.optimize import linprog
rng = np.random.default_rng(16)
def suku(X, w, grid):                               # N,M per (alternatif, kriteria, titik kisi)
    Y = X[:, :, None, :]*grid[None, None, :, None]
    return w[None, :, None]*np.sqrt((Y**2).mean(3)), w[None, :, None]*np.sqrt(((1-Y)**2).mean(3))
def lp(N, M, th, tetap):                            # maks g: D_p>=gW, D_i<=-gW, D=N-th(N+M), sebaran per kriteria
    m, n, K = N.shape; D = N-th*(N+M); W = 1.0
    A = np.r_[-D[:1].reshape(1, -1), D[1:].reshape(m-1, -1)]; A = np.c_[A, np.full(m, W)]
    E = np.zeros((n, n*K+1)); 
    for j in range(n): E[j, j*K:(j+1)*K] = 1
    bd = [(0, 1)]*(n*K)+[(None, None)]
    for j, g in tetap.items():
        for q in range(K): bd[j*K+q] = (1, 1) if q == g else (0, 0)
    r = linprog(np.r_[np.zeros(n*K), -1], A_ub=A, b_ub=np.zeros(m), A_eq=E, b_eq=np.ones(n), bounds=bd, method='highs')
    return (-r.fun, np.clip(r.x[:-1].reshape(n, K), 0, None)) if r.status == 0 else (-9, None)
def main():
    grid = np.linspace(.1, 1, 10); langgar = 0; pos = np.zeros(3, int)
    for timpang in (0, 1):
        for n, m in ((8, 15), (8, 60), (20, 15), (20, 60), (40, 60)):
            rugi = []; rugi0 = []; batas = []; pec = []
            for _ in range(6):
                w = np.arange(1, n+1)**(-1.5 if timpang else 0.); w = w/w.sum()
                X = np.sort(rng.random((m, n, 3)), 2); X[0] = X[0]*.9+.12; X /= X.max((0, 2))[None, :, None]
                N, M = suku(X, w, grid)
                sel = lambda q, th: min((lambda D: np.r_[D[0], -D[1:]])(sum(N[:, j, q[j]]-th*(N[:, j, q[j]]+M[:, j, q[j]]) for j in range(n))))
                ths = np.linspace(.2, .8, 13); H = 2 if timpang else 0
                pol = max((lp(N, M, th, {})[0], th) for th in ths); g0, th = pol
                def bulat(P):
                    return max(sel([rng.choice(len(grid), p=P[j]/P[j].sum()) for j in range(n)], th) for _ in range(200))
                g, P = lp(N, M, th, {}); b0 = bulat(P); rugi0.append(g-b0)
                if H:                                # cacah kriteria berat
                    c = max(((lambda r: (r[0], t, r[1]))(lp(N, M, th, dict(enumerate(t)))) for t in itertools.product(range(0, 10, 3), repeat=H)), key=lambda z: z[0])
                    b1 = bulat(c[2]); rugi.append(c[0]-b1)
                else: rugi.append(g-b0); c = (g,)
                L = np.sqrt((w[H:]**2).sum()*np.log(m)/2); batas.append(L); langgar += rugi[-1] > L
                pec.append((P.max(1) < .999).sum()); pos += [g0 > 0, b0 > 0, 1]
            print(f'timpang={timpang} n={n:2d} m={m:2d} | rugi pembulatan maks {max(rugi):.4f} (tanpa cacah {max(rugi0):.4f}) | batas Hoeffding {batas[0]:.4f} | pecahan maks {max(pec)}')
    print('sela LP>0, sela bulat>0, total:', pos, '| pelanggaran batas', langgar)
main()
