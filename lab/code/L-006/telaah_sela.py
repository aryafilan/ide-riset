"""Telaah terpisah Teorema 17' dan 19 (tidak mengimpor sertifikat_tegas.py).
A. Teorema 19, dekat: lam_F-1/4, lam_R, dan dua laju B2 ditulis sebagai fungsi rasional mu; pembilang diperiksa bebas akar pada
   [mu*, mu*+1/10] dengan barisan Sturm (sympy, eksak).
B. Teorema 19, jauh: 40 selang sama panjang; lam dari program linear, sup_s H < 0 diperiksa eksak di kedua ujung.
C. Teorema 19: mu_p dihitung langsung dari definisi; cari kemenangan atas F, R, G dengan s sembarang (3 nilai per kelompok) lewat SLSQP
   dan catat jarak terbesar s ke rancangan.
D. Teorema 17': maksimumkan jumlah jarak b_v ke {0,1} dan 1-beta di bawah kendala 2 dan syarat (2), beberapa U."""
import numpy as np, sympy as sp
from fractions import Fraction as Q
from scipy.optimize import linprog, minimize, brentq
C = 10; X = sp.Symbol('m')
def rancang(a):
    s = lambda t, m: (1-m)*t+m*t*t
    tot = lambda t, m: (s(t[0], m)+s(a*t[0], m))/2+C*s(t[1], m)+C*s(t[2], m)-sp.Rational(21, 2)*(1-m)
    p = (sp.Rational(1, 2), 0, sp.Rational(4, 5)); mu = sp.solve(tot(p, X), X)[0]; T = [p]
    for v, u in ((1, sp.Rational(1, 8)), (0, sp.Rational(157, 1000)), (sp.Rational(1, 2), sp.Rational(1, 20))):
        x = sp.Symbol('x'); r = [z for z in sp.Poly(tot((v, u, x), mu), x).nroots(n=30) if 0 < z < 1]; assert len(r) == 1
        T.append((sp.S(v), u, sp.Rational(int(sp.floor(r[0]*10**12+sp.Rational(1, 2))), 10**12)))
    return mu, T
def A(a):
    mu, T = rancang(a); s = lambda t: (1-X)*t+X*t*t; hasil = []
    Ai = [sp.Rational(21)*1+sum(w*((1-y)**2+y**2-1) for w, y in ((sp.S.Half, t[0]), (sp.S.Half, a*t[0]), (C, t[1]), (C, t[2]))) for t in T]
    lF = sp.cancel((s(sp.S.Half)-s(a/2))/(s(sp.S.One)-s(a))); lR = sp.cancel((Ai[0]-lF*Ai[1])/Ai[2])
    h = lambda q: lF*s(q*T[1][2])+lR*s(q*T[2][2])-s(q*T[0][2]); q = sp.Symbol('q')
    laju = sp.cancel((h(sp.S.One)-h(q))/(1-q))
    for f in (lF-sp.Rational(1, 4), lR, laju.subs(q, a), laju.subs(q, 1)):
        n, d = sp.fraction(sp.together(sp.cancel(f))); lo, hi = mu, mu+sp.Rational(1, 10)
        ok = all(sp.Poly(g, X).count_roots(lo, hi) == 0 for g in (n, d) if g.has(X)) and f.subs(X, lo) > 0
        hasil.append((bool(ok), round(float(min(f.subs(X, lo+(hi-lo)*sp.Rational(i, 20)) for i in range(21))), 5)))
    return hasil
def B(a):
    mu, T = rancang(a); q = lambda z: Q(int(sp.fraction(z)[0]), int(sp.fraction(z)[1])); mu, a = q(mu), q(a); T = [[q(z) for z in t] for t in T]
    s = lambda y, m: (1-m)*y+m*y*y; w = (1, C, C)
    def sup(l, m):
        co = [-1]+l; v = -sum(co)*Q(21, 2)*(1-m)
        for g in range(3):
            f = lambda z: sum(c*s(z*t[g], m) for c, t in zip(co, T)); c2 = m*sum(c*t[g]**2 for c, t in zip(co, T)); c1 = (1-m)*sum(c*t[g] for c, t in zip(co, T))
            k = [f(a), f(Q(1))]
            if c2 < 0 and a <= -c1/(2*c2) <= 1: k.append(f(-c1/(2*c2)))
            v += w[g]*max(k)
        return v
    lo = mu+Q(1, 10); n = 40; pt = [lo+(1-lo)*Q(i, n) for i in range(n+1)]; buruk = Q(-99)
    for u, v in zip(pt, pt[1:]):
        R, r = [], []; F = np.array(T, float)                 # min z: sup H(u), sup H(v) <= z, epigraf per ujung dan kelompok
        for e, m in enumerate((float(u), float(v))):
            for g in range(3):
                for z in np.linspace(float(a), 1, 61):
                    y = s(z*F[:, g], m); row = np.zeros(10); row[:3] = y[1:]; row[4+3*e+g] = -1; R.append(row); r.append(y[0])
            row = np.zeros(10); row[:3] = -10.5*(1-m); row[3] = -1; row[4+3*e:7+3*e] = w; R.append(row); r.append(-10.5*(1-m))
        o = linprog([0, 0, 0, 1]+[0]*6, A_ub=R, b_ub=r, bounds=[(0, 50)]*3+[(None, None)]*7, method='highs')
        l = [Q(max(0, round(z*10**7)), 10**7) for z in o.x[:3]]; buruk = max(buruk, sup(l, u), sup(l, v))
    return buruk < 0, float(buruk)
def Ck(a, rng, it=400):
    mu, T = rancang(a); a = float(a); T = np.array(T, float); w0 = np.array([1, C, C.__float__()])
    def cc(t, q):                                             # q: 3 nilai dan 3 berat per kelompok
        N = M = 0
        for g in range(3):
            p = np.abs(q[9+3*g:12+3*g])+1e-9; p = p/p.sum()*w0[g]; y = q[3*g:3*g+3]*t[g]; N += p@(1-y)**2; M += p@y**2
        return N/(N+M)
    sela = lambda q: min(cc(T[0], q)-cc(t, q) for t in T[1:]); best = -9; jarak = 0
    def d(q):
        z = 0
        for g in range(3):
            p = np.abs(q[9+3*g:12+3*g])+1e-9; p = p/p.sum()*w0[g]; y = q[3*g:3*g+3]; z += p@(np.minimum(y-a, 1-y) if g == 0 else 1-y)
        return z
    for _ in range(it):
        q0 = np.r_[rng.uniform(a, 1, 9), rng.random(9)]
        r = minimize(lambda z: -100*z[-1], np.r_[q0, sela(q0)], method='SLSQP', bounds=[(a, 1)]*9+[(0, 1)]*9+[(None, None)],
                     constraints={'type': 'ineq', 'fun': lambda z: [100*(cc(T[0], z)-cc(t, z)-z[-1]) for t in T[1:]]}, options=dict(maxiter=300))
        v = sela(r.x[:-1]); best = max(best, v)
        if v > -1e-7: jarak = max(jarak, d(r.x[:-1]))
    return best, jarak
def D(U, c, k, L, rng, it=60):
    a = 0. if U is None else 1/U; K = k*L; n = 2*K; e = lambda s: s/3**.5+np.sqrt(1-2*s/3+s*s/3)-1
    S = (1+a)*K/2; E = K*(e(a)+e(1.))/2; x = (n*S/3**.5+c*L*n)/((S+K)*E+n*S); best = [0, 0]
    un = lambda q: (np.abs(q[4:8])+1e-9)/(np.abs(q[4:8])+1e-9).sum()*K
    def g(q):
        p = un(q); SV = p@q[:4]; b = q[8]
        return [(SV/b-S+c*L)/L, (S+c*L-SV/b)/L, (x*(SV+K*b)*(p@e(q[:4]))-n*(3**-.5-x)*SV)/(n*L)]
    for j, obj in enumerate((lambda q: un(q)@np.minimum(q[:4]-a, 1-q[:4])/(1-a)/(c*L), lambda q: (1-q[8])*k/c)):
        for _ in range(it):
            q0 = np.r_[rng.choice([a, 1, (1+a)/2, .9], 4), rng.random(4), rng.uniform(.8, 1)]
            r = minimize(lambda q: -obj(q), q0, method='SLSQP', bounds=[(a, 1)]*4+[(0, 1)]*4+[(.01, 1)], constraints={'type': 'ineq', 'fun': g}, options=dict(maxiter=300))
            if min(g(r.x)) > -1e-7: best[j] = max(best[j], obj(r.x))
    return [round(float(z), 3) for z in best]
if __name__ == '__main__':
    rng = np.random.default_rng(5)
    for rho in (1, sp.Rational(1, 4)):
        a = 1/(1+sp.S(rho)); print(f'rho={rho} A dekat (bebas akar, minimum 21 titik): {A(a)}', flush=True)
        print(f'rho={rho} B jauh 40 selang (semua negatif, sup H/K terbesar): {B(a)}', flush=True)
        print(f'rho={rho} C (sela terbaik atas F,R,G pada c=0; jarak/K terbesar dari rancangan bila sela>-1e-7): {Ck(a, rng)}', flush=True)
    for U in (1.25, 2, 10, None):
        for c, k in ((.01, 3), (.001, 3), (.001, 10), (.0001, 10)):
            print(f"17' U={U} c={c} k={k}: maks (jumlah jarak)/(cL), (1-beta)k/c = {D(U, c, k, 6, rng)}", flush=True)
