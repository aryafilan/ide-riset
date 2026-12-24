"""(1) Graf bipartit lengkap tak berbobot K_{c,b}: harga eksak mendekati konstanta m-bonacci dari bawah.
(2) Reduksi NP-sukar dua taraf: gabungan P_3 berbobot; harga<=4/3 iff ada himpunan bagian berjumlah sepertiga."""
import random,itertools
from fractions import Fraction as F
from verifikasi_bantu import bon
for m in range(1,9):
    r=bon(m)
    for c in (10,100,10000):
        b=[];x=0
        for k in range(m-1): x=(x+1)/r; b.append(max(1,round(c*x)))
        b.append(c); prev=[0]+b[:-1]
        # lompat pada i, atau tidak pernah (tak mungkin: daun terakhir sangat banyak)
        h=min(max([F(prev[i]+c,b[i])]+[F(1)]) for i in range(m))
        print(m,c,round(float(h),6),round(r,6))
random.seed(3);ya=0
for _ in range(3000):
    n=random.randint(1,7);a=[random.randint(1,12) for _ in range(n)];A=sum(a)
    # eksak: pusat 2a, daun taraf-1 a, daun taraf-2 besar; D1 memuat pusat atau daun (atau keduanya)
    best=min(max(F(sum(a[i]*(2 if p[i] else 1) for i in range(n)),A),F(sum(a[i]*(2 if p[i] else 3) for i in range(n)),2*A)) for p in itertools.product((0,1),repeat=n))
    ss=any(3*sum(a[i] for i in range(n) if p[i])==A for p in itertools.product((0,1),repeat=n))
    assert (best<=F(4,3))==ss and best>=F(4,3); ya+=ss
print("reduksi cocok pada 3000 instance; jawaban ya:",ya)
