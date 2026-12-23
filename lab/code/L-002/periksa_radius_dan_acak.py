"""L-002: (1) rumus radius pemisahan (w_{n-k+1}-b(u,v))/2; (2) batas (beta+1)/2 urutan acak pada ambang tetap."""
import random, itertools
from fractions import Fraction as F
from struktur_partisi import comps, apart
from permainan_kueri import bond
random.seed(7)

bad = n1 = 0
for _ in range(1500):
    n = random.randint(3, 6); al = list(itertools.combinations(range(n), 2))
    E = random.sample(al, random.randint(n - 1, len(al)))
    if len(set(comps(n, E))) > 1: continue
    w = random.sample(range(0, 200, 2), len(E))
    o = sorted(range(len(E)), key=lambda i: w[i]); mst = []; cur = []
    bott = {}
    for i in o:
        L = comps(n, cur)
        if L[E[i][0]] != L[E[i][1]]:
            cur.append(E[i]); mst.append(w[i]); L2 = comps(n, cur)
            for p in itertools.combinations(range(n), 2):
                if L[p[0]] != L[p[1]] and L2[p[0]] == L2[p[1]]: bott[p] = w[i]
    for k in range(2, n):
        for p in bott:
            if bott[p] <= mst[n - k - 1]:
                r = F(mst[n - k] - bott[p], 2); e = F(1, 8); n1 += 1
                f = lambda q: apart(n, E, [(x - q, x + q) for x in w], k, *p)
                if (r > e and f(r - e)) or not f(r + e): bad += 1
print("radius: diperiksa", n1, "penyimpangan", bad)

bad = n2 = 0; mx = {}
for _ in range(1500):
    n = random.randint(2, 4)
    E = [tuple(random.sample(range(n), 2)) for _ in range(random.randint(n - 1, 6))]
    if len(set(comps(n, E))) > 1: continue
    b = bond(n, E); m = len(E)
    for low in itertools.product([0, 1], repeat=m):
        lab = comps(n, [E[i] for i in range(m) if low[i]])
        opt = sum(lab[a] != lab[c] for a, c in E) + n - len(set(lab))
        tot = cnt = 0
        for o in itertools.permutations(range(m)):
            cur = []; q = 0
            for i in o:
                L = comps(n, cur)
                if L[E[i][0]] != L[E[i][1]]:
                    q += 1
                    if low[i]: cur.append(E[i])
            tot += q; cnt += 1
        r = F(tot, cnt * opt); n2 += 1; mx[b] = max(mx.get(b, 0), r)
        if r > F(b + 1, 2): bad += 1
    if n2 > 6000: break
print("acak: diperiksa", n2, "penyimpangan", bad, {k: str(v) for k, v in sorted(mx.items())})
