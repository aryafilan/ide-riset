"""L-005, Q.1: apakah konstanta 6 pada nilai program linear poros tajam?
Ukuran kappa(a) = min_i LP_i / OPT. Analisis Proposisi 8 memberi kappa <= 6 (lewat rerata berbobot).
Pendakian bukit pada matriks kecil (nilai a dari kisi 0.25) memaksimumkan kappa. Hasil hanya batas BAWAH bagi sup kappa.
"""
import random, sys
from revisi_paling_sedikit import eksak, lp_poros, matriks
def kappa(a):
    o, _, ok = eksak(a, tl=60)
    if not ok or o == 0: return 0, o
    return min(lp_poros(a, i)[1] for i in range(len(a)))/o, o
def daki(n, benih, it):
    rng = random.Random(benih); w = [rng.uniform(-1, 1) for _ in range(n)]
    a = matriks(n, lambda i, j: round(4*(w[j]-w[i]+rng.choice([0, 0, 0, 2.5, -2.5])))/4)
    best, o = kappa(a)
    for _ in range(it):
        i, j = rng.sample(range(n), 2); old = a[i][j]
        a[i][j] = round(4*(old+rng.choice([-1.5, -1, -.5, -.25, .25, .5, 1, 1.5])))/4; a[j][i] = -a[i][j]
        k, oo = kappa(a)
        if k >= best: best, o = k, oo
        else: a[i][j] = old; a[j][i] = -old
    return best, o, a
if __name__ == "__main__":
    it = int(sys.argv[1]) if len(sys.argv) > 1 else 300
    hasil = []
    for n in (5, 6, 7, 8):
        for b in range(3):
            k, o, a = daki(n, 100*n+b, it); hasil.append((k, n, o)); print("n=%d benih=%d kappa=%.3f OPT=%d" % (n, b, k, o), flush=True)
    print("kappa terbesar %.3f (batas analisis 6)" % max(hasil)[0])
