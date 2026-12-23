"""L-002, Teorema 9: strategi lawan pada r berkas berukuran b (selang (0,2)) dan p sisi tunggal (1,3).
Diperiksa: (i) keadaan tetap belum pasti sampai semua kueri terpakai, untuk semua urutan (kecil) atau urutan acak;
(ii) OPT akhir = p bila sisi terakhir yang selesai adalah sisi tunggal, = r bila berkas.
sejajar=1: semua sisi tunggal sejajar (k-1=1). Argumen: benih banyak_urutan"""
import sys, random, itertools
from struktur_partisi import comps
from algoritma_ikatan import state, opt, beta_k

def inst(r, b, p, par):
    E = [(i, i + 1) for i in range(r) for _ in range(b)] + [((r, r + 1) if par else (r + i, r + i + 1)) for i in range(p)]
    # upper ends sedikit diperkecil, batas bawah sedikit diperbesar: seri dipecah seperti pada Lema P1
    m = len(E); iv = [((0 if i < r * b else 1) + 1e-6 * (i + 1), (2 if i < r * b else 3) - 1e-6 * (i + 1)) for i in range(m)]
    n = max(map(max, E)) + 1
    return n, E, iv, n - r

def play(r, b, p, par, order):
    n, E, iv, k = inst(r, b, p, par); m = len(E); lo = [x[0] for x in iv]; up = [x[1] for x in iv]
    left = [b] * r; fl = p
    for t, i in enumerate(order):
        assert state(n, E, lo, up, k) is not None, ("pasti terlalu awal", r, b, p, par, order, t)
        e = 1e-3 * (i + 1) / m
        if i < r * b:
            j = i // b; left[j] -= 1
            others = any(left[x] for x in range(r))
            if left[j]: w = 1.9 + e
            elif not others and fl: w = 1.9 + e      # berkas terakhir selesai lebih dulu daripada sisi tunggal
            else: w = 0.5 + e
        else:
            fl -= 1
            w = 1.5 + e if fl == 0 and any(left) else 2.5 + e
        lo[i] = up[i] = w
    assert state(n, E, lo, up, k) is None
    o = opt(n, E, [x[0] for x in iv], [x[1] for x in iv], lo, k)[0]
    assert o == (r if order[-1] < r * b else p), (o, order)
    return m, o

random.seed(int(sys.argv[1])); N = int(sys.argv[2]); tot = 0
for r in range(1, 5):
    for b in range(1, 5):
        for p in range(1, 6):
            for par in (0, 1):
                m = r * b + p
                if m > 16: continue
                n, E, iv, k = inst(r, b, p, par)
                if k < 2 or r > n - 2: continue
                if n <= 7 and (par == 0 or p <= b): assert beta_k(n, E, k) == b, (r, b, p, par, beta_k(n, E, k))
                orders = itertools.permutations(range(m)) if m <= 6 else (random.sample(range(m), m) for _ in range(N))
                for o in orders: play(r, b, p, par, o); tot += 1
print("urutan diperiksa", tot, "tanpa pelanggaran")
