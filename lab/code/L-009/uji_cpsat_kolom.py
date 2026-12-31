"""Telaah Teorema 12 (L-009): model kolom dengan CP-SAT.

Langkah 1 (label baris tepat 1..4D, w = W) dibuktikan dengan dua baris hitungan, jadi
model ini hanya memuat titik kolom C dengan label bijektif {4D+1..N} dan syarat
f(A_i) = W untuk setiap himpunan. Tidak ada pemaksaan label lain yang diandaikan.
  (a) sasaran tanpa penyelesaian RN3DM: diharapkan INFEASIBLE;
  (b) sasaran dengan penyelesaian: diharapkan FEASIBLE, lalu bentuknya dicocokkan;
  (c) sasaran dengan penyelesaian, ditambah syarat ada titik F yang labelnya bukan f0
      atau titik Z yang labelnya di luar f0(Z): diharapkan INFEASIBLE. Label di dalam Z
      boleh dipertukarkan, karena teorema hanya memaksa himpunannya.
Pemakaian: python3 uji_cpsat_kolom.py a|b|c batas_detik
"""
import itertools
import sys
import time

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from ortools.sat.python import cp_model

import uji_label_berurutan as U


def model(I):
    D, N, W = I["D"], I["N"], I["W"]
    m = cp_model.CpModel()
    f = {u: m.NewIntVar(4 * D + 1, N, str(u)) for u in I["C"]}
    m.AddAllDifferent(list(f.values()))
    seen = set()
    for A in I["A"]:
        k = frozenset(A)
        if k in seen:
            continue
        seen.add(k)
        m.Add(sum(f[u] for u in A) == W)
    return m, f


def jalan(m, batas):
    s = cp_model.CpSolver()
    s.parameters.max_time_in_seconds = batas
    s.parameters.num_workers = 8
    t = time.time()
    st = s.Solve(m)
    return s, s.StatusName(st), time.time() - t


def main():
    mode, batas = sys.argv[1], float(sys.argv[2])
    n = 4
    P = list(itertools.permutations(range(1, n + 1)))
    semua = [t for t in itertools.combinations_with_replacement(range(2, 2 * n + 1), n) if sum(t) == n * (n + 1)]
    rn = lambda t: any(all(p[j] + q[j] == t[j] for j in range(n)) for p in P for q in P)
    tidak = [t for t in semua if not rn(t)]
    ya = [t for t in semua if rn(t)]
    if mode == "a":
        for t in tidak:
            I = U.bangun(list(t))
            m, f = model(I)
            s, st, dt = jalan(m, batas)
            print(f"(a) tau={t} |C|={len(f)} himpunan={len(set(map(frozenset, I['A'])))}: {st} ({dt:.1f} s)", flush=True)
    elif mode == "b":
        for t in ya[:2]:
            I = U.bangun(list(t))
            m, f = model(I)
            s, st, dt = jalan(m, batas)
            msg = ""
            if st in ("OPTIMAL", "FEASIBLE"):
                okF = all(s.Value(f[u]) == u for u in I["F"])
                okZ = sorted(s.Value(f[u]) for u in I["Z"]) == I["Z"]
                xy = sorted(s.Value(f[v]) for v in I["C"] if isinstance(v, tuple))
                msg = f" F=f0:{okF} himpunan label Z = f0(Z):{okZ} label x,y = X0uY0:{xy == sorted(I['X'] + I['Y'])}"
            print(f"(b) tau={t}: {st} ({dt:.1f} s){msg}", flush=True)
    else:
        t = ya[0]
        I = U.bangun(list(t))
        m, f = model(I)
        zlo = min(I["Z"])
        d = []
        for u in I["F"]:  # titik F berlabel lain
            b = m.NewBoolVar(f"d{u}")
            m.Add(f[u] != u).OnlyEnforceIf(b)
            d.append(b)
        for u in I["Z"]:  # titik Z berlabel di luar f0(Z)
            b = m.NewBoolVar(f"z{u}")
            m.Add(f[u] < zlo).OnlyEnforceIf(b)
            d.append(b)
        m.AddBoolOr(d)
        s, st, dt = jalan(m, batas)
        print(f"(c) tau={t}, ada titik F berlabel bukan f0 atau titik Z berlabel di luar f0(Z): {st} ({dt:.1f} s)", flush=True)


if __name__ == "__main__":
    main()
