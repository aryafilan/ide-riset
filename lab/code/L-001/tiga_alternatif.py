# m=3: cari kasus alternatif 1 menjadi terbaik hanya di bagian dalam muka berdimensi 2
import numpy as np
rng=np.random.default_rng(5); N=60
G=np.array([(a,b,N-a-b) for a in range(N+1) for b in range(N+1-a)])/N; bd=(G==0).any(1)
def run(M,name,its=4000,starts=25):
    W=G@M
    def s(x):
        A=W@(x**2).T;B=W@((1-x)**2).T;c=A/(A+B); g=c[:,0]-c[:,1:].max(1)
        return min(g[~bd].max(),-g[bd].max())
    best=(-9,None)
    for _ in range(starts):
        x=rng.random((3,3));v=s(x);st=.3
        for i in range(its):
            y=np.clip(x+rng.normal(0,st*(1-i/its)+.005,(3,3)),0,1);z=s(y)
            if z>v:x,v=y,z
        if v>best[0]:best=(v,x)
    print(name,"margin terbaik",best[0],np.round(best[1],3).tolist(),flush=True)
run(np.eye(3),"simpleks penuh"); run(np.array([[1,0,0],[1,1,0],[1,1,1]])/np.array([[1],[2],[3]]),"ordinal")
