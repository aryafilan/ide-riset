"""L-002: cari instance dengan LP > beta_k+1 secara terarah, dan ukur himpunan pemukul bulat.
Keluarga: graf bersisi ganda kecil, selang berujung bulat bertumpang tindih kuat, sampel lebih besar."""
import random,sys,itertools,time
from lp_cicalese_laber import lp,beta
rng=random.Random(int(sys.argv[1])); T=float(sys.argv[2]); t0=time.time()
def pukul(m,C):
    for s in range(1,m+1):
        for W in itertools.combinations(range(m),s):
            W=set(W)
            if all(W&c for c in C): return s
tot=sama=0; mx=-9; hp=-9; ex=None; exh=None
while time.time()-t0<T:
    n=rng.randint(4,6); m=rng.randint(n,8)
    pohon=[(rng.choice([i-1,rng.randrange(i)]),i) for i in range(1,n)]
    E=list(pohon)
    while len(E)<m:
        E.append(rng.choice(pohon) if rng.random()<.6 else tuple(sorted(rng.sample(range(n),2))))
    k=rng.randint(2,n-1)
    gaya=rng.random()
    if gaya<.4: I=[rng.choice([(0,2),(1,3),(0,3),(1,2)]) for _ in E]
    elif gaya<.7: I=[(rng.randint(0,2),rng.randint(3,5)) for _ in E]
    else: I=[(lambda a:(a,a+rng.randint(1,5)))(rng.randint(0,5)) for _ in E]
    v,C=lp(n,E,I,k,40,rng)
    if not C: continue
    if v<1.9 and rng.random()<.5: continue
    v,C=lp(n,E,I,k,250,rng)
    if not C: continue
    b=beta(n,E,k);tot+=1;d=v-b-1;sama+=abs(d)<1e-7
    if d>mx: mx=d;ex=(v,b,n,k,E,I,sorted(map(sorted,C)))
    h=pukul(m,C)-b-1
    if h>hp: hp=h;exh=(v,b,n,k,E,I,sorted(map(sorted,C)))
print("instance",tot,"LP=b+1:",sama,"maks LP-(b+1)",mx,"maks pemukul-(b+1)",hp);print("LP",ex)
if hp>0: print("PEMUKUL",exh)
