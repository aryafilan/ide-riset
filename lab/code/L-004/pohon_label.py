"""L-004: batas bawah harga untuk relasi ekuivalensi fuzzy.
Barisan ukuran D_1<..<D_m (klaster taraf l berisi paling banyak D_l titik).
Label taraf l: k_l buah; label taraf L memperhalus label taraf l.
Syarat perlu untuk tiap l<L dan q: sum_rho min(c_L(rho),q) >= min(q*D_l,D_L)
(Gale-Ryser: klaster D_L tersusun dari klaster berukuran D_l sebanyak mungkin).
Cari apakah ada pohon label dengan k_l <= floor(R*D_l). Bila tidak: harga > R... (terbukti
oleh pencarian lengkap). Bila ada: hanya syarat perlu, bukan bukti kecukupan."""
import sys
from fractions import Fraction as F
sys.setrecursionlimit(10000)
def ada(D,R):
    k=[int(R*d) for d in D]           # lebih banyak label tidak pernah merugikan
    m=len(D); gagal=set(); simpul=[0]
    # anc[l][x]=indeks label taraf l leluhur x; pohon dibangun taraf demi taraf
    def ok(anc,j):
        for l in range(j):
            c={}
            for p in anc: c[p[l]]=c.get(p[l],0)+1
            v=list(c.values())
            for q in range(1,-(-D[j]//D[l])+1):
                if sum(min(x,q) for x in v)<min(q*D[l],D[j]): return False
        return True
    def kanon(anc):
        # bentuk kanonik pohon: rekursif menurut leluhur
        def f(rows,d):
            if d==len(rows[0]): return len(rows)
            g={}
            for r in rows: g.setdefault(r[d],[]).append(r)
            return tuple(sorted((f(x,d+1) for x in g.values()),key=repr))
        return repr(f(anc,0))
    def sebar(anc,tot):
        """semua cara membagi tot anak ke label sekarang (tiap label >=1), hingga simetri kasar"""
        n=len(anc)
        def rec(i,sisa):
            if i==n:
                if sisa==0: yield ()
                return
            for x in range(sisa,-1,-1):
                if i and anc[i][:-1]==anc[i-1][:-1] and x>prev[i-1]: continue
                prev[i]=x
                for r in rec(i+1,sisa-x): yield (x,)+r
        prev=[0]*n
        yield from rec(0,tot-n)
    def dfs(j,anc):
        # anc: daftar tuple leluhur sampai taraf j-1 (termasuk diri sendiri)
        if j==m: return anc
        key=(j,kanon(anc))
        if key in gagal: return None
        simpul[0]+=1
        for ex in sebar(anc,k[j]):
            baru=[];
            for p,x in zip(anc,ex): baru+= [p]*(x+1)
            if not ok(baru,j): continue
            r=dfs(j+1,[p+(i,) for i,p in enumerate(baru)])
            if r is not None: return r
        gagal.add(key); return None
    return dfs(1,[(i,) for i in range(k[0])]),simpul[0]
def harga(D):
    kand=sorted({F(x,d) for d in D for x in range(d,2*d)})
    for R in kand:
        r,s=ada(D,R)
        if r is not None: return R,s
    return None
if __name__=="__main__":
    import itertools
    for D in [(3,4,8,9),(2,3,4,6),(1,2,3,4,5,6),tuple(range(1,9)),tuple(range(1,10)),tuple(range(1,11))]:
        print(D,harga(D),flush=True)
    N=int(sys.argv[1]) if len(sys.argv)>1 else 9
    for m in (3,4):
        best=(F(1),())
        for D in itertools.combinations(range(2,N+1),m):
            h=harga(D)[0]
            if h>best[0]: best=(h,D); print("m",m,best,flush=True)
        print("m",m,"maks sampai",N,best,flush=True)
