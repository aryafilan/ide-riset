"""L-002, Proposisi 10: beta_k(G + (k-1) daun) = ikatan terbesar G. Pemeriksaan pada graf sederhana acak kecil."""
import random
from struktur_partisi import comps
from algoritma_ikatan import beta_k
random.seed(1); c = 0
while c < 300:
    n = random.randint(3, 5); E = [(i, j) for i in range(n) for j in range(i) if random.random() < .7]
    if len(set(comps(n, E))) > 1: continue
    b = beta_k(n, E, 1)
    for k in (2, 3): assert beta_k(n + k - 1, E + [(random.randrange(n), n + i) for i in range(k - 1)], k) == b
    c += 1
print("graf", c, "tanpa penyimpangan")
