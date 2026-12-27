"""L-006 Teorema 3: reduksi himpunan bebas -> umpan pada domain berbatas. Cek eksak + pencarian penyangkal."""
from fractions import Fraction as Q
import itertools, networkx as nx, numpy as np
from networkx.generators.atlas import graph_atlas_g
from scipy.optimize import minimize
def bangun(G,k,eta=Q(1,100)):
    V=list(G); n=len(V); e=Q(1,1000*n); h=Q(1,2); t=Q(3,4); b=Q(2,3)
    g0=lambda s:8*s-Q(3,2)*s*s; g1=lambda s:8*s-Q(15,4)*s*s
    GA=k*g0(1)+(n-k)*g0(h); GB=k*g1(1)+(n-k)*g1(h)
    def baris(rhs,x): return [b+e*e*rhs/4,b]+x      # kendala: sum psi >= rhs
    X=[[b,b]+[h]*n, baris(GA/2-eta,[Q(0)]*n), baris(-GB/4-eta,[t]*n)]
    for a,c in G.edges(): X.append(baris(-(g1(1)+g1(h))/4-Q(1,10),[t if v in(a,c) else h for v in V]))
    X+=[[Q(1),Q(0)]+[Q(1)]*n,[Q(0),Q(1)]+[Q(0)]*n]
    return X,[Q(1),Q(1)]+[e]*n
def menang(X,w,s,umpan=True):
    s=[Q(1),Q(1)]+list(s); Y=X+([[Q(0),Q(0)]+[1/a for a in s[2:]]] if umpan else [])
    NM=[(sum((c*x*a)**2 for c,x,a in zip(w,r,s)),sum((c*(1-x*a))**2 for c,x,a in zip(w,r,s))) for r in Y]
    N,M=NM[0]; return min((N*m-nn*M) for nn,m in NM[1:])
if __name__=="__main__":
    rng=np.random.default_rng(1); ya=tidak=0; salah=0; terdekat=-9
    for G in graph_atlas_g():
        n=len(G)
        if n<2 or n>5: continue
        a=max(len(c) for c in nx.find_cliques(nx.complement(G)))
        for k in range(1,n+1):
            X,w=bangun(G,k)
            if k<=a:
                ya+=1
                S=next(S for S in itertools.combinations(G,k) if G.subgraph(S).number_of_edges()==0)
                if menang(X,w,[Q(1) if v in S else Q(1,2) for v in G])<=0: salah+=1
            else:
                tidak+=1; e2=float(w[2])**2; m0=2/9
                Xf=np.array(X,float); V=len(X)
                # margin terskala tanpa galat pembatalan: hitung dgn Fraction pada titik calon
                g0=lambda s:8*s-1.5*s*s; g1=lambda s:8*s-3.75*s*s
                GA=k*6.5+(n-k)*3.625; GB=k*4.25+(n-k)*3.0625; E=list(G.edges()); ix={v:i for i,v in enumerate(G)}
                def f(s):
                    r=[.5*g0(s).sum()-GA/2+.01, -.25*g1(s).sum()+GB/4+.01]+[-.25*(g1(s[ix[a]])+g1(s[ix[b]]))+7.3125/4+.1 for a,b in E]
                    return -min(r)
                cand=[np.array(c) for c in itertools.product([.5,.75,1],repeat=n)]
                cand=sorted(cand,key=f)[:4]+[rng.uniform(.5,1,n) for _ in range(3)]
                for c in cand:
                    r=minimize(f,c,method='Nelder-Mead',bounds=[(.5,1)]*n,options=dict(maxiter=600))
                    s=[Q(float(x)).limit_denominator(10**6) for x in np.clip(r.x,.5,1)]
                    v=menang(X,w,s); terdekat=max(terdekat,-r.fun)
                    if v>0: salah+=1; print('PENYANGKAL',G.edges(),k,s)
    print('instance ya',ya,'tidak',tidak,'salah',salah,'margin terbaik pada instance tidak',terdekat)
