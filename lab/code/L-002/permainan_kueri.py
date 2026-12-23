"""L-002: rasio kompetitif deterministik optimal (minimaks eksak) untuk memastikan k-klaster.

Selang buka berujung bilangan bulat; nilai kueri diambil dari titik tengah sel dan titik bulat di dalam selang.
Pasti(P): ada tau sehingga semua sisi silang mempunyai batas bawah >= tau dan setiap bagian
terhubung oleh sisi dengan batas atas <= tau (sisi terkueri berselang satu titik).
Dibandingkan dengan beta = ukuran ikatan (bond) terbesar pada multigraf.
"""
import itertools, random, sys
from functools import lru_cache
from fractions import Fraction as F
from struktur_partisi import comps, canon, partitions

def bond(n, E):
    b = 0
    for m in range(1, 2 ** (n - 1)):
        s = [(m >> v) & 1 for v in range(n)]
        if len(set(comps(n, [e for e in E if s[e[0]] == s[e[1]]]))) == 2:
            b = max(b, sum(s[a] != s[c] for a, c in E))
    return b

def ratio(n, E, iv, k):
    """selang trivial ditulis (a,a)"""
    m = len(E); Ps = [P for P in partitions(n) if len(set(P)) == k]
    cr = [[i for i in range(m) if P[E[i][0]] != P[E[i][1]]] for P in Ps]
    def certain(lo, up):
        for P, c in zip(Ps, cr):
            t = min((lo[i] for i in c), default=10 ** 9)
            if len(set(comps(n, [E[i] for i in range(m) if i not in c and up[i] <= t]))) == k: return True
        return False
    unc = [i for i in range(m) if iv[i][0] < iv[i][1]]
    vals = {i: [F(x, 2) for x in range(2 * iv[i][0] + 1, 2 * iv[i][1])] for i in unc}
    @lru_cache(None)
    def cert(state):
        s = dict(state)
        return certain([s.get(i, iv[i][0]) for i in range(m)], [s.get(i, iv[i][1]) for i in range(m)])
    @lru_cache(None)
    def opt(state):  # semua terisi: ukuran sertifikat minimum
        for r in range(len(state) + 1):
            for S in itertools.combinations(state, r):
                if cert(S): return r
    @lru_cache(None)
    def minopt(state):
        d = dict(state); free = [i for i in unc if i not in d]
        return min(opt(tuple(sorted(list(state) + list(zip(free, c))))) for c in itertools.product(*[vals[i] for i in free]))
    if cert(()): return F(1)
    @lru_cache(None)
    def f(state):
        if cert(state): return F(len(state), minopt(state))
        d = dict(state); best = None
        for i in unc:
            if i in d: continue
            w = F(0)
            for v in vals[i]:
                w = max(w, f(tuple(sorted(state + ((i, v),)))))
                if best is not None and w >= best: break
            if best is None or w < best: best = w
        return best
    return f(())

if __name__ == "__main__":
    seed, N, U = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    random.seed(seed); rec = {}
    for _ in range(N):
        n = random.randint(2, 5)
        while True:
            E = [tuple(random.sample(range(n), 2)) for _ in range(random.randint(n - 1, U + 2))]
            if len(set(comps(n, E))) == 1: break
        unc = set(random.sample(range(len(E)), min(U, len(E))))
        iv = []
        for i in range(len(E)):
            if i in unc: a, b = sorted(random.sample(range(4), 2)); iv.append((a, b))
            else: a = random.randint(0, 3); iv.append((a, a))
        b = bond(n, E)
        for k in range(2, n):
            r = ratio(n, E, iv, k)
            if r > rec.get(b, (0,))[0]: rec[b] = (r, n, E, iv, k)
    for b in sorted(rec): print("beta", b, "rasio", rec[b][0], rec[b][1:])
