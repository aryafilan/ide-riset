"""L-002, Teorema 1-3: partisi k-klaster single linkage yang dapat terjadi pada bobot selang.

Dibandingkan: (a) semua urutan bobot yang mungkin (enumerasi semua permutasi sisi yang
terealisasi oleh bobot dalam selang buka), (b) partisi-k terhubung pada minor H_tau.
Juga memeriksa rumus pasangan dan himpunan terminal.
"""
import itertools, random, sys
from collections import deque

def comps(n, edges):
    p = list(range(n))
    def f(x):
        while p[x] != x: x = p[x]
        return x
    for a, b in edges:
        p[f(a)] = f(b)
    return tuple(f(v) for v in range(n))

def canon(lab):
    d = {}
    return tuple(d.setdefault(x, len(d)) for x in lab)

def realizable_order(order, iv):
    # ada w_e di selang buka dengan w naik menurut order <=> maks l sebelumnya < u
    m = -10**9
    for e in order:
        m = max(m, iv[e][0])
        if m >= iv[e][1]: return False
    return True

def brute(n, E, iv, k):
    out = set()
    for o in itertools.permutations(range(len(E))):
        if not realizable_order(o, iv): continue
        cur = []
        c = n
        lab = tuple(range(n))
        for e in o:
            if c == k: break
            l2 = canon(comps(n, cur + [E[e]]))
            if len(set(l2)) < c:
                c -= 1; cur.append(E[e]); lab = l2
        if c == k: out.add(canon(lab))
    return out

def cells(iv):
    pts = sorted({x for a in iv for x in a})
    return [(a + b) / 2 for a, b in zip(pts, pts[1:])] + [pts[0] - 1, pts[-1] + 1]

def partitions(n):
    def rec(i, lab, m):
        if i == n: yield tuple(lab); return
        for c in range(m + 1):
            yield from rec(i + 1, lab + [c], max(m, c + 1))
    yield from rec(0, [], 0)

def minor(n, E, iv, t):
    M = [E[i] for i in range(len(E)) if iv[i][1] < t]
    A = [E[i] for i in range(len(E)) if iv[i][0] < t]
    return comps(n, M), A

def struct(n, E, iv, k):
    out = set()
    for t in cells(iv):
        lab, A = minor(n, E, iv, t)
        for P in partitions(n):
            if len(set(P)) != k: continue
            if any(lab[u] == lab[v] and P[u] != P[v] for u in range(n) for v in range(u)): continue
            if canon(comps(n, [e for e in A if P[e[0]] == P[e[1]]])) == P: out.add(P)
    return out

def steiner(nodes, adj, T):
    T = set(T); rest = [x for x in nodes if x not in T]
    for r in range(len(rest) + 1):
        for S in itertools.combinations(rest, r):
            U = T | set(S); s = {next(iter(U))}; q = deque(s)
            while q:
                x = q.popleft()
                for y in adj[x]:
                    if y in U and y not in s: s.add(y); q.append(y)
            if s == U: return len(U)
    return None

def together(n, E, iv, k, T):
    for t in cells(iv):
        lab, A = minor(n, E, iv, t)
        nodes = set(lab); adj = {x: set() for x in nodes}
        for a, b in A:
            if lab[a] != lab[b]: adj[lab[a]].add(lab[b]); adj[lab[b]].add(lab[a])
        c = len(set(comps(n, A)))
        s = steiner(nodes, adj, {lab[v] for v in T})
        if s is not None and c <= k <= len(nodes) - s + 1: return True
    return False

def apart(n, E, iv, k, u, v):
    for t in cells(iv):
        lab, A = minor(n, E, iv, t)
        if lab[u] == lab[v]: continue
        cc = comps(n, A); c = len(set(cc))
        if c + (cc[u] == cc[v]) <= k <= len(set(lab)): return True
    return False

if __name__ == "__main__":
    random.seed(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
    N = int(sys.argv[2]) if len(sys.argv) > 2 else 400
    bad = 0; ntest = 0
    for _ in range(N):
        n = random.randint(3, 5)
        allE = list(itertools.combinations(range(n), 2))
        while True:
            E = random.sample(allE, random.randint(n - 1, min(7, len(allE))))
            if len(set(comps(n, E))) == 1: break
        iv = []
        for _e in E:
            a, b = sorted(random.sample(range(9), 2)); iv.append((a, b))
        for k in range(1, n + 1):
            B = brute(n, E, iv, k); S = struct(n, E, iv, k); ntest += 1
            if B != S: bad += 1; print("beda", n, E, iv, k, B ^ S)
            for r in (2, 3):
                for T in itertools.combinations(range(n), r):
                    if any(len({P[v] for v in T}) == 1 for P in B) != together(n, E, iv, k, T): bad += 1; print("T", T)
            for u, v in itertools.combinations(range(n), 2):
                if any(P[u] != P[v] for P in B) != apart(n, E, iv, k, u, v): bad += 1; print("pisah", u, v)
    print("instance-k:", ntest, "penyimpangan:", bad)
