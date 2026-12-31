"""Kontrol kepekaan untuk uji_cpsat_kolom.py (Teorema 12, L-009).

Dua himpunan dibuang dari reduksi, lalu ditanyakan apakah ada pelabelan kolom dengan
titik F berlabel bukan f0 atau titik Z berlabel di luar f0(Z). Bila pemecah menemukannya,
himpunan yang dibuang memang diperlukan dan uji (c) memang dapat gagal.
  k1: relasi {b+1,b+5} = {b+2,b+4} dibuang (yang membuang suku (-1)^i);
  k2: relasi Q = P (yang memaksa beta = 0) dibuang.
"""
import itertools
import sys
import time

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from ortools.sat.python import cp_model

import uji_label_berurutan as U


def uji(I, buang, batas):
    D, N, W = I["D"], I["N"], I["W"]
    m = cp_model.CpModel()
    f = {u: m.NewIntVar(4 * D + 1, N, str(u)) for u in I["C"]}
    m.AddAllDifferent(list(f.values()))
    seen = set()
    for i, A in enumerate(I["A"]):
        k = frozenset(A)
        if i in buang or k in seen:
            continue
        seen.add(k)
        m.Add(sum(f[u] for u in A) == W)
    zlo, d = min(I["Z"]), []
    for u in I["F"]:
        b = m.NewBoolVar(f"d{u}")
        m.Add(f[u] != u).OnlyEnforceIf(b)
        d.append(b)
    for u in I["Z"]:
        b = m.NewBoolVar(f"z{u}")
        m.Add(f[u] < zlo).OnlyEnforceIf(b)
        d.append(b)
    m.AddBoolOr(d)
    s = cp_model.CpSolver()
    s.parameters.max_time_in_seconds = batas
    s.parameters.num_workers = 8
    t = time.time()
    st = s.StatusName(s.Solve(m))
    beda = []
    if st in ("OPTIMAL", "FEASIBLE"):
        beda = [(u, s.Value(f[u])) for u in I["F"] if s.Value(f[u]) != u][:6]
    return st, time.time() - t, beda


def main():
    I = U.bangun([2, 4, 6, 8])
    g = I["g"]
    j1 = g - 3  # urutan relasi: g-3 relasi geser, lalu {b+1,b+5}, lalu Q=P
    for nama, j in (("k1", j1), ("k2", j1 + 1)):
        st, dt, beda = uji(I, {2 * j, 2 * j + 1}, float(sys.argv[1]) if len(sys.argv) > 1 else 300)
        print(f"{nama}: {st} ({dt:.1f} s); contoh label F yang berubah: {beda}", flush=True)


if __name__ == "__main__":
    main()
