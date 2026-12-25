"""Contoh r=3 (L-002): aturan leksikografis Teorema 12 gagal pada matroid tak modular, untuk setiap f di luar C.
Hanya f = 25, yaitu anggota C, yang menolong pada keadaan ini.
Graf 5 titik, k=2. Memakai uji mandiri dari definisi. Pakai: python3 contoh_leksikografis_r3.py"""
from itertools import product, combinations
E = ["14","25","12","13","24","24'","34","34'","35"]; m = len(E)
l = [0,1,2,3,4,5,6,7,8]; u = [0,100,101,102,103,104,105,106,107]   # sisi 14 sudah dikueri
r = 3
def rk(S):
    p = list(range(6)); c = 0
    for i in S:
        a, b = int(E[i][0]), int(E[i][1])
        while p[a] != a: a = p[a]
        while p[b] != b: b = p[b]
        if a != b: p[a] = b; c += 1
    return c
def kena(W):
    for t in [x + .5 for x in range(-1, 108)]:
        pil = []
        for i in range(m):
            if i in W or l[i] == u[i]: pil.append([(l[i] < t, u[i] < t)])
            else: pil.append([(x, x) for x in ((True,) if l[i] < t else ()) + ((False,) if u[i] > t else ())])
        for v in product(*pil):
            if rk([i for i in range(m) if v[i][1]]) >= r >= rk([i for i in range(m) if v[i][0]]): return False
    return True
nama = lambda W: "{" + ",".join(E[i] for i in W) + "}"
print("sudah pasti?", any(rk([i for i in range(m) if u[i] < t + .5]) >= r >= rk([i for i in range(m) if l[i] < t + .5]) for t in range(-1, 108)))
B = (2, 3)
print("B leksikografis", nama(B), "mengenai semua:", kena(B), "| f yang berhasil:", [E[f] for f in range(m) if f not in B and kena(B + (f,))])
for W in [(2, 4, 5), (2, 4, 5, 6)]: print(nama(W), kena(W))
for q in (1, 2, 3, 4): print("banyak W berukuran", q, "yang mengenai semua:", sum(kena(W) for W in combinations(range(1, m), q)))
