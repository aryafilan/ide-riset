"""L-005, sesi 2026-12-26 23.32 WIB: pencarian mendaki instance yang membuat kuadrat terkecil berulang (lsiter)
dan program linear L1 global jauh lebih buruk daripada OPT, dibandingkan algoritma poros (jaminan 10/delta).
Nilai a_ij diambil dari kisi {-4,...,4}/2; delta = 0.25; n = 6 dan 8."""
import sys, random
sys.path.insert(0, __file__.rsplit('/',1)[0])
from revisi_paling_sedikit import eksak
from percobaan_ahp import lsiter, l1, poroslp, pelanggar
rng=random.Random(7); d=0.25; t=1+d
G=[x/2 for x in range(-8,9)]
def nilai(a,f):
    o,_,_=eksak(a,tl=30)
    return (len(pelanggar(a,f(a),t))+1)/(o+1), o
for n,nama,f in [(6,'lsiter',lambda a:lsiter(a,t)),(6,'l1',l1),(8,'lsiter',lambda a:lsiter(a,t)),(6,'poroslp',lambda a:poroslp(a,t))]:
    best=None
    for awal in range(4):
        a=[[0.]*n for _ in range(n)]
        for i in range(n):
            for j in range(i+1,n): a[i][j]=rng.choice(G); a[j][i]=-a[i][j]
        v,o=nilai(a,f)
        for it in range(150):
            i,j=sorted(rng.sample(range(n),2)); old=a[i][j]; a[i][j]=rng.choice(G); a[j][i]=-a[i][j]
            v2,o2=nilai(a,f)
            if v2>=v: v,o=v2,o2
            else: a[i][j]=old; a[j][i]=-old
        z=len(pelanggar(a,f(a),t))
        if best is None or v>best[0]: best=(v,z,o,[r[:] for r in a])
    print(n,nama,'(keluaran+1)/(OPT+1) terbesar %.2f: keluaran %d, OPT %d'%best[:3])
    if nama!='poroslp':
        a=best[3]; print('   pada instance itu poroslp melanggar',len(pelanggar(a,poroslp(a,t),t)))
