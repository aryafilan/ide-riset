"""Radius umpan rho*(p) pada TOPSIS min-maks (L-006, Teorema 7).

Umpan menurunkan lantai: s_j=1/(1+rho_j) di [s0,1], s0=1/(1+rho).
N=sum w^2(1-s t)^2, M'=sum w^2 s^2 t^2. p menang bila ada th di [0,1] dengan
(1-th)N_p-th M'_p>=0 dan (1-th)N_i-th M'_i<0 untuk i!=p.
Relaksasi: y_j menggantikan s_j^2, s_j^2<=y_j<=(1+s0)s_j-s0 (lambung cembung).
Batas bawah: relaksasi tak layak pada semua selang th. Batas atas: titik murni yang menang.
Batas numerik (LP titik mengambang), bukan aritmetika eksak.
"""
import numpy as np, sys, time
from scipy.optimize import linprog, minimize

def sisa(T, w2, p, s):
    """max_i log-nisbah; negatif berarti p menang tegas."""
    N = ((1-s*T)**2*w2).sum(1); M = ((s*T)**2*w2).sum(1)
    r = M/np.maximum(N, 1e-300)         # makin kecil makin baik
    return r[p]-np.delete(r, p).min()

def dapat_menang(T, p):
    D = np.delete(T, p, 0)**2-T[p]**2   # sum a_j (t_i^2-t_p^2)>0
    m, n = D.shape
    r = linprog(np.r_[np.zeros(n), -1], A_ub=np.c_[-D, np.ones(m)], b_ub=np.zeros(m),
                A_eq=[np.r_[np.ones(n), 0]], b_eq=[1], bounds=[(0, 1)]*n+[(None, None)])
    return -r.fun > 1e-9

def relaks(T, w2, p, s0, t1, t2, K=12):
    m, n = T.shape; W = w2.sum()
    A = []; b = []
    def baris(t, th, tanda):
        # tanda*((1-th)*sum w2(1-2st)+(1-2th)*sum w2 y t^2) + g <= 0
        A.append(np.r_[tanda*-2*(1-th)*w2*t, tanda*(1-2*th)*w2*t*t, W]); b.append(-tanda*(1-th)*W)
    baris(T[p], t1, -1)
    for i in range(m):
        if i != p: baris(T[i], t2, 1)
    A = [np.array(A)]; b = [np.array(b)]
    for a in np.linspace(s0, 1, K):     # y>=2as-a^2
        A.append(np.c_[2*a*np.eye(n), -np.eye(n), np.zeros(n)]); b.append(np.full(n, a*a))
    A.append(np.c_[-(1+s0)*np.eye(n), np.eye(n), np.zeros(n)]); b.append(np.full(n, -s0))
    r = linprog(np.r_[np.zeros(2*n), -1], A_ub=np.vstack(A), b_ub=np.concatenate(b),
                bounds=[(s0, 1)]*n+[(None, None)]*n+[(None, 1)], method='highs')
    return -r.fun, r.x[:n]

def layak(T, w2, p, rho, lebar=1e-6):
    """(relaksasi layak?, titik s dari relaksasi)."""
    s0 = 1/(1+rho); tumpuk = [(0., 1.)]
    while tumpuk:
        a, b = tumpuk.pop()
        g, s = relaks(T, w2, p, s0, a, b)
        if g < -1e-9: continue
        c = (a+b)/2; gc, sc = relaks(T, w2, p, s0, c, c)
        if gc >= 0 or b-a < lebar: return True, np.clip(sc, s0, 1)
        tumpuk += [(a, c), (c, b)]
    return False, None

def perbaiki(T, w2, p, s0, s, rng, ulang=3):
    f = lambda x: sisa(T, w2, p, x)
    best = np.clip(s, s0, 1); fb = f(best); n = len(s)
    for k in range(ulang):
        x = best.copy() if k == 0 else np.clip(best+rng.normal(0, .3*(1-s0), n), s0, 1)
        fx = f(x); st = .5*(1-s0)
        while st > 1e-4*(1-s0) and fx >= 0:
            maju = False
            for j in rng.permutation(n):
                for v in (x[j]+st, x[j]-st, s0, 1.):
                    y = x.copy(); y[j] = min(1, max(s0, v)); fy = f(y)
                    if fy < fx-1e-14: x, fx, maju = y, fy, True
            z = np.clip(x+rng.normal(0, st, n), s0, 1); fz = f(z)
            if fz < fx: x, fx, maju = z, fz, True
            if not maju: st /= 2
        if fx < fb: best, fb = x, fx
        if fb < 0: break
    return best, fb

def radius(T, w, p, tol=1e-3, maks=1e3, seed=0):
    """(batas bawah, batas atas, s) untuk rho*(p)."""
    rng = np.random.default_rng(seed); w2 = np.asarray(w, float)**2; n = T.shape[1]
    if sisa(T, w2, p, np.ones(n)) < 0: return 0., 0., np.ones(n)
    if not dapat_menang(T, p): return np.inf, np.inf, None
    lo, hi = 0., 1.                     # skala rho/(1+rho)=1-s0
    top = maks/(1+maks); hi = top; titik = []
    while hi-lo > tol*max(hi, 1e-2):
        c = (lo+hi)/2; ok, s = layak(T, w2, p, c/(1-c))
        if ok: hi = c; titik.append(s)
        else: lo = c
    LB = lo/(1-lo)
    a, b, sb = lo, top, None            # batas atas
    awal = titik[-1] if titik else np.full(n, 1-top)
    while b-a > tol*max(b, 1e-2):
        c = (a+b)/2; s0 = 1-c; ok = False
        for s in (awal, sb if sb is not None else awal, s0+(1-s0)*(rng.random(n) < .5)):
            x, fx = perbaiki(T, w2, p, s0, s, rng)
            if fx < 0: ok = True; break
        if ok: b, sb = c, x
        else: a = c
    return LB, (b/(1-b) if sb is not None else np.inf), sb

def acak(m, n, rng):
    X = rng.random((m, n)); return (X.max(0)-X)/(X.max(0)-X.min(0))

if __name__ == '__main__':
    rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 0)
    ul = int(sys.argv[2]) if len(sys.argv) > 2 else 15
    print(' m   n  | uji  tak-dapat | median LB  median UB | celah (UB-LB)/UB: median  p90  maks | <=0.1  <=1 | detik')
    for m, n in [(4, 3), (4, 6), (4, 12), (8, 4), (8, 8), (8, 16), (15, 6), (15, 12)]:
        L = []; U = []; mati = 0; t0 = time.time()
        while len(L)+mati < ul:
            T = acak(m, n, rng); w = rng.dirichlet(np.ones(n)*3); w2 = w*w
            r = ((T**2)*w2).sum(1)/(((1-T)**2)*w2).sum(1)
            p = np.argsort(r)[1]        # peringkat kedua
            lb, ub, s = radius(T, w, p)
            if np.isinf(lb): mati += 1; continue
            if s is not None: assert sisa(T, w2, p, s) < 0 and s.min() >= 1/(1+ub)-1e-12
            L.append(lb); U.append(ub)
        L = np.array(L); U = np.array(U)
        with np.errstate(invalid='ignore'):
            g = np.where(np.isinf(U), 1, (U-L)/U)
        print(f'{m:2d} {n:3d}  | {ul:3d}  {mati:3d} | {np.median(L):8.4f}  {np.median(U):8.4f} | {np.median(g):.4f} {np.quantile(g,.9):.4f} {g.max():.4f} | {np.mean(U<=.1):.2f} {np.mean(U<=1):.2f} | {time.time()-t0:.0f}', flush=True)
