"""Radius umpan pada tiga matriks keputusan terbit (min-maks, jarak Euclides).
Sumber: Shih, Shyur, Hu (2026) Contoh 1 (Wang dan Luo) dan Contoh 2 (disederhanakan dari
Hwang dan Yoon); Wang dkk. (JUSIFO 12(1), 2026) Tabel 1 dengan tiga vektor bobot.
Peringkat awal dihitung ulang dengan min-maks, jadi dapat berbeda dari artikelnya."""
import numpy as np
from radius_umpan import radius, dapat_menang
P = np.array([[88,5,5,5,3,5],[90,5,4,5,4,4],[86,5,3,5,3,3],[91,4,2,4,4,4],[92,5,3,5,5,5],[89,5,2,5,5,3],[87,4,4,5,5,3]], float)
S = {
 'Wang-Luo': (np.array([[36,42,43,70],[25,50,45,80],[28,45,50,75],[24,40,47,100]], float), [.25]*4, ['A1','A2','A3','A4']),
 'Pesawat': (np.array([[2,1500,20000],[2.5,2700,18000],[1.8,2000,21000],[2.2,1800,20000]]), [1/3]*3, ['A1','A2','A3','A4']),
 'Pemasok RECA': (P, [.1910,.1806,.1347,.1850,.1544,.1544], list('DTSRAFU')),
 'Pemasok G2M': (P, [.1638,.1646,.1724,.1642,.1673,.1676], list('DTSRAFU')),
 'Pemasok LOPCOW': (P, [.0058,.1620,.2622,.1519,.2008,.2174], list('DTSRAFU')),
}
for nm, (X, w, a) in S.items():
    w = np.array(w); T = (X.max(0)-X)/(X.max(0)-X.min(0))
    N = (w**2*(1-T)**2).sum(1); M = (w**2*T**2).sum(1)
    C = np.sqrt(N)/(np.sqrt(N)+np.sqrt(M)); o = np.argsort(-C)
    print(nm, '| urutan', ' '.join(f'{a[i]}:{C[i]:.3f}' for i in o))
    for i in o[1:]:
        if not dapat_menang(T, i): print('  ', a[i], 'tidak dapat dimenangkan'); continue
        lb, ub, s = radius(T, w, i)
        print('  ', a[i], f'radius {lb:.4f} sampai {ub:.4f}', '' if s is None else 'rho_j '+str(np.round(1/s-1, 2)))

def eksak():
    """Periksa umpan konkret secara rasional: p harus menang di antara semua alternatif, termasuk umpan."""
    from fractions import Fraction as F
    for nm, X, p, rho in [('Wang-Luo A2', S['Wang-Luo'][0], 1, [.43,0,.43,0]), ('Wang-Luo A1', S['Wang-Luo'][0], 0, [0,1.07,1.07,1.07]),
                          ('Pesawat A4', S['Pesawat'][0], 3, [.32,.32,0]), ('Pesawat A3', S['Pesawat'][0], 2, [.45,.26,0])]:
        X = [[F(str(v)) for v in r] for r in X]; K = list(zip(*X))
        d = [min(k)-F(str(r))*(max(k)-min(k)) for k, r in zip(K, rho)]
        Y = X+[d]; K = list(zip(*Y))
        q = [sum(((v-min(k))/(max(k)-min(k)))**2 for v, k in zip(r, K))/sum(((max(k)-v)/(max(k)-min(k)))**2 for v, k in zip(r, K)) for r in Y]
        assert all(q[p] > q[i] for i in range(len(q)) if i != p) and q[-1] == min(q)
        print('eksak:', nm, 'menang dengan umpan', [float(v) for v in d])
eksak()
