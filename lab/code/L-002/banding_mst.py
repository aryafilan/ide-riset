"""L-002: banyak kueri sampai partisi menjadi k klaster PASTI, pada graf citra dan data titik.
   Semua metode berhenti dengan uji kepastian yang sama (Lema P1), jadi yang dibandingkan hanya urutan kuerinya.
     ikatan : algoritma Teorema 7
     mst    : gaya U-RED (Erlebach dkk.): cari siklus/potongan yang belum pasti untuk pohon merentang minimum,
              kueri dua sisi saksinya; berhenti begitu partisi pasti
     ambang : tiap langkah kueri sisi berselang memuat titik tengah [b,a] yang terlebar (heuristik)
     dua    : tiap putaran kueri kedua sisi penentu a dan b saja (heuristik dua sisi)
     acak   : urutan acak atas sisi yang belum diketahui
   OPT dihitung dengan Teorema 5.
   Argumen: benih banyak_ulangan"""
import random, sys, statistics as S
from algoritma_ikatan import kruskal, state, choose, opt

def grid(h, w, rng, reg, noise):
    """citra sintetis: 'reg' daerah Voronoi berintensitas berbeda + derau; bobot = beda intensitas"""
    c = [(rng.uniform(0, h), rng.uniform(0, w)) for _ in range(reg)]
    lev = [i * 100 / max(1, reg - 1) for i in range(reg)]; rng.shuffle(lev)
    I = [[lev[min(range(reg), key=lambda t: (c[t][0]-y)**2 + (c[t][1]-x)**2)] + rng.gauss(0, noise) for x in range(w)] for y in range(h)]
    E = []; W = []
    for y in range(h):
        for x in range(w):
            for dy, dx in ((0, 1), (1, 0)):
                if y+dy < h and x+dx < w:
                    E.append((y*w+x, (y+dy)*w+x+dx)); W.append(abs(I[y][x] - I[y+dy][x+dx]))
    return h*w, E, W

def points(n, reg, rng, sd):
    """graf lengkap dari titik pada campuran Gauss di bidang"""
    c = [(rng.uniform(0, 100), rng.uniform(0, 100)) for _ in range(reg)]
    P = [(rng.gauss(c[i % reg][0], sd), rng.gauss(c[i % reg][1], sd)) for i in range(n)]
    E = [(i, j) for i in range(n) for j in range(i)]
    return n, E, [((P[i][0]-P[j][0])**2 + (P[i][1]-P[j][1])**2) ** .5 for i, j in E]

def jalan(n, E, iv, W, k, pilih):
    lo = [x[0] for x in iv]; up = [x[1] for x in iv]; q = 0
    while True:
        st = state(n, E, lo, up, k)
        if st is None: return q, kruskal(n, E, up, k)[0]
        for i in pilih(n, E, lo, up, k, st):
            if lo[i] < up[i]: lo[i] = up[i] = W[i]; q += 1

def p_ikatan(n, E, lo, up, k, st):
    B, f = choose(n, E, lo, up, k, st); return B + ([f] if f is not None else [])

def p_mst(n, E, lo, up, k, st):
    """T = pohon merentang minimum menurut batas bawah. Sisi g di luar T yang selangnya memotong sisi
       siklusnya menjadi saksi bersama sisi siklus berbatas atas terbesar."""
    _, T = kruskal(n, E, lo, 1); adj = [[] for _ in range(n)]; inT = set(T)
    for i in T: a, b = E[i]; adj[a].append((b, i)); adj[b].append((a, i))
    for g in sorted((i for i in range(len(E)) if i not in inT), key=lambda i: (lo[i], i)):
        s, t = E[g]; prev = {s: None}; Q = [s]
        for v in Q:
            if v == t: break
            for u, i in adj[v]:
                if u not in prev: prev[u] = (v, i); Q.append(u)
        path = []; v = t
        while prev[v]: v, i = prev[v]; path.append(i)
        h = max(path, key=lambda i: (up[i], i))
        if up[h] > lo[g]:
            c = [i for i in (g, h) if lo[i] < up[i]]
            if c: return c
    # pohonnya pasti, tetapi letak potongannya belum: urutkan bobot pohon seperti seleksi
    a, b = st[0], st[1]; return [next(i for i in T if lo[i] < up[i] and lo[i] <= a and up[i] >= b)]

def p_ambang(n, E, lo, up, k, st):
    z = (st[0] + st[1]) / 2; c = [i for i in range(len(E)) if lo[i] <= z <= up[i] and lo[i] < up[i]]
    if not c: c = [i for i in range(len(E)) if lo[i] <= st[0] and up[i] >= st[1] and lo[i] < up[i]]
    return [max(c, key=lambda i: up[i] - lo[i])]

def p_dua(n, E, lo, up, k, st):
    """hanya dua sisi penentu: sisi ke-(n-k) Kruskal menurut u dan sisi ke-(n-k+1) menurut l"""
    return [i for i in {st[4], st[5]} if lo[i] < up[i]] or p_ambang(n, E, lo, up, k, st)   # cadangan bila a=b sudah diketahui

def main():
    rng = random.Random(int(sys.argv[1])); R = int(sys.argv[2])
    def p_acak(n, E, lo, up, k, st): return [rng.choice([i for i in range(len(E)) if lo[i] < up[i]])]
    M = {"ikatan": p_ikatan, "mst": p_mst, "ambang": p_ambang, "dua": p_dua, "acak": p_acak}
    print("data | lebar | tak pasti | OPT |", " | ".join(M), "| ikatan kalah dari mst | kalah dari ambang | kalah dari dua")
    for nama, buat in (("citra 9x9, 3 daerah", lambda: grid(9, 9, rng, 3, 4)), ("citra 9x9, derau besar", lambda: grid(9, 9, rng, 3, 15)),
                       ("titik n=24, terpisah", lambda: points(24, 3, rng, 4)), ("titik n=24, tumpang-tindih", lambda: points(24, 3, rng, 15))):
        for leb in (5, 20):
            res = {x: [] for x in M}; O = []; kal = [0, 0, 0]; tp = []
            while len(O) < R:
                n, E, W = buat(); k = 3; iv = []
                W = [x + 1e-7 * i for i, x in enumerate(W)]
                for x in W: d = rng.uniform(0, leb); t = rng.random(); iv.append((x - d * t - 1e-9, x + d * (1 - t) + 1e-9))
                if state(n, E, [x[0] for x in iv], [x[1] for x in iv], k) is None: continue
                r, _, P = opt(n, E, [x[0] for x in iv], [x[1] for x in iv], W, k); O.append(r); tp.append(len(E)); ref = None
                for x, p in M.items():
                    q, lab = jalan(n, E, iv, W, k, p)
                    kan = tuple(lab.index(v) for v in lab); assert ref in (None, kan); ref = kan
                    assert q >= r; res[x].append(q)
                kal[0] += res["ikatan"][-1] > res["mst"][-1]; kal[1] += res["ikatan"][-1] > res["ambang"][-1]; kal[2] += res["ikatan"][-1] > res["dua"][-1]
            print(f"{nama} | {leb} | {S.mean(tp):.0f} | {S.mean(O):.1f} |", " | ".join(f"{S.mean(res[x]):.1f}" for x in M), f"| {kal[0]}/{R} | {kal[1]}/{R} | {kal[2]}/{R}", flush=True)

if __name__ == "__main__": main()
