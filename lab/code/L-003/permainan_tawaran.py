"""beta_m: nilai permainan tawaran luring dengan m taraf b1<=..<=bm=1.
Pemain memilih himpunan taraf S yang memuat m; ongkos taraf i = jumlah b_s, s<=min{s in S: s>=i}, dibagi b_i.
beta_m = maks_b min_S maks_i. Pencarian: pendakian acak + penghalusan. Hanya komputasi (batas bawah numerik)."""
import itertools,math,random
def nilai(b):
    # DP Pareto tidak perlu: m kecil, enumerasi S
    m=len(b);best=9e9
    for mask in range(1<<(m-1)):
        tot=0;r=0;i=0
        for s in range(m):
            if s==m-1 or mask>>s&1:
                tot+=b[s]; r=max(r,tot/b[i]); i=s+1
                if r>=best:break
        best=min(best,r)
    return best
random.seed(1)
for m in range(1,8):
    B=0
    for rep in range(12):
        x=[-random.random()*m/1.5 for _ in range(m-1)];x.sort();x.append(0)
        c=nilai([math.exp(v) for v in x]);it=12000
        for t in range(it):
            T=.02*1e-5**(t/it);sc=10**(-5*random.random());y=x[:]
            if random.random()<.4:y[random.randrange(m-1) if m>1 else 0]+=sc*random.gauss(0,1)
            else:y=[v+sc*random.gauss(0,1) for v in y]
            y[-1]=0
            if any(y[i]>y[i+1] for i in range(m-1)):continue
            d=nilai([math.exp(v) for v in y])
            if d>=c or random.random()<math.exp((d-c)/T):x,c=y,d
        if c>B:B=c;X=x
    print(m,round(B,5),[round(math.exp(v),4) for v in X],flush=True)
