# Kasus linear: r_i(w)=p_i.w/q_i.w, politop P={l<=w<=h, sum w=1}. Uji: tanda selisih diputuskan oleh rusuk P (2 alternatif)
import numpy as np, itertools
rng=np.random.default_rng(3)
def verts(l,h):
    n=len(l);V=set()
    for f in range(n):
        for S in itertools.product((0,1),repeat=n-1):
            w=np.zeros(n);o=[j for j in range(n) if j!=f]
            for j,s in zip(o,S): w[j]=h[j] if s else l[j]
            w[f]=1-w.sum()
            if l[f]-1e-12<=w[f]<=h[f]+1e-12: V.add(tuple(np.round(w,12)))
    return np.array(sorted(V))
def edges(V,l,h):
    E=[]
    for a,b in itertools.combinations(range(len(V)),2):
        if (np.abs(V[a]-V[b])>1e-9).sum()==2: E.append((a,b))
    return E
T=np.linspace(0,1,201)[:,None]
bad=0;tot=0;needE=0;dec=0;sep=0
for it in range(1500):
    n=int(rng.integers(3,6)); c=rng.dirichlet(np.ones(n)*3); d=rng.uniform(.05,.6); l=c*(1-d);h=np.minimum(1,c*(1+d))
    V=verts(l,h);E=edges(V,l,h)
    x=rng.random((2,n)); 
    if it%2: P=x;Q=np.abs(1-x)*rng.uniform(.6,1.4,(2,n))   # bentuk jumlah jarak fuzzy
    else: P=x**2;Q=(1-x)**2
    f=lambda W:(W@P[0])*(W@Q[1])-(W@P[1])*(W@Q[0])
    fv=f(V); fe=np.concatenate([f(V[a]*(1-T)+V[b]*T) for a,b in E])
    L=rng.exponential(size=(4000,len(V)))**4; L/=L.sum(1,keepdims=True); fi=f(L@V)
    tot+=1
    bad+=(fi.min()<-1e-7 and fe.min()>-1e-9) or (fi.max()>1e-7 and fe.max()<1e-9)
    needE+=(fv.min()>1e-7 and fe.min()<-1e-7) or (fv.max()<-1e-7 and fe.max()>1e-7)
    r=(V@P.T)/(V@Q.T); dec+=fe.min()>=0 or fe.max()<=0; sep+=r[:,0].min()>=r[:,1].max() or r[:,1].min()>=r[:,0].max()
print("rusuk: total",tot,"pelanggaran",bad,"titik sudut tak cukup",needE,"dominasi",dec/tot,"selang terpisah",sep/tot)
# m=3: apakah interior dimensi 2 benar-benar diperlukan (simpleks bobot, 3 kriteria)
G=np.array([(a,b,120-a-b) for a in range(121) for b in range(121-a)])/120.; bd=(G==0).any(1)
found=0;ex=None
for it in range(40000):
    x=np.round(rng.random((3,3)),1); r=(G@(x**2).T)/(G@((1-x)**2).T+1e-15)
    g=r[:,0]/(r[:,1:].max(1)+1e-15)
    if g[bd].max()<.98 and g[~bd].max()>1.0: 
        found+=1; ex=x if ex is None else ex
print("m=3 butuh interior:",found,"contoh",None if ex is None else ex.tolist())
