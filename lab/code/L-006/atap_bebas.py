"""L-006 Teorema 4: domain [0, tak hingga) (lantai terikat, atap bebas) tetap NP-hard. Cek identitas, lema jangkar, dan reduksi.
Jalankan: python3 atap_bebas.py"""
from fractions import Fraction as Q
import itertools, networkx as nx, numpy as np, sympy as sp
from networkx.generators.atlas import graph_atlas_g
from scipy.optimize import minimize
h,t3,b=Q(1,2),Q(3,4),Q(2,3); Y1,Y2=Q(38,39),Q(6,13)
g0=lambda s:8*s-Q(3,2)*s*s; g1=lambda s:8*s-Q(15,4)*s*s
def identitas():
    s1,s2=sp.symbols('s1 s2',positive=True); t=sp.Rational(2,3); y=(sp.Rational(38,39),sp.Rational(6,13))
    N=t**2*(s1**2+s2**2); M=(1-t*s1)**2+(1-t*s2)**2; c=N/M
    F=lambda v:(v[0]*s1)**2+(v[1]*s2)**2-c*((1-v[0]*s1)**2+(1-v[1]*s2)**2)
    S1,S2=s1+s2,s1**2+s2**2; f=(y[0]-t)**2+(y[1]-t)**2
    return sp.simplify(F(y)+F(y[::-1])-f*9*S2*(2-S1)/(9-6*S1+2*S2))==0
def bangun(G,k):
    V=list(G); n=len(V); e=Q(1,10**6*n*n); eta=Q(1,100); eta2=Q(1,1000*n); sg=e*e*n
    GA=k*g0(1)+(n-k)*g0(h); GB=k*g1(1)+(n-k)*g1(h)
    br=lambda r,x:[b+e*e*r/4,b]+x
    X=[[b,b]+[h]*n, br(GA/2-eta,[Q(0)]*n), br(-GB/4-eta,[t3]*n)]
    X+=[br(-(g1(1)+g1(h))/4-Q(1,10),[t3 if v in E else h for v in V]) for E in G.edges()]
    X+=[br(g0(h)/2-eta2,[Q(0) if v==z else h for v in V]) for z in V]
    X+=[[Y1-sg,Y2-sg]+[h]*n,[Y2-sg,Y1-sg]+[h]*n]          # jangkar
    X+=[[Q(1),Q(0)]+[Q(1)]*n,[Q(0),Q(1)]+[Q(0)]*n]
    return X,[Q(1),Q(1)]+[e]*n
def nisbah(X,w,s):
    return [(sum((c*x*a)**2 for c,x,a in zip(w,r,s)),sum((c*(1-x*a))**2 for c,x,a in zip(w,r,s))) for r in X]
def menang(X,w,s,umpan=True):
    R=nisbah(X+([[Q(0),Q(0)]+[1/a for a in s[2:]]] if umpan else []),w,s); N,M=R[0]
    ok=all(N*m>nn*M for nn,m in R[1:]); kalah=(not umpan) or all(R[-1][0]*m<nn*R[-1][1] for nn,m in R[:-1]); return ok,kalah
if __name__=="__main__":
    print('identitas jangkar',identitas())
    rng=np.random.default_rng(3); ya=tidak=salah=0; top=-9; jangkar=0; terjauh=0
    for G in graph_atlas_g():
        n=len(G)
        if n<2 or n>5: continue
        al=max(len(c) for c in nx.find_cliques(nx.complement(G))); E=list(G.edges()); ix={v:i for i,v in enumerate(G)}
        for k in range(1,n+1):
            X,w=bangun(G,k); e2=w[2]**2*n
            # lema jangkar: rentang dasar acak, dekat maupun jauh dari 1
            for _ in range(6):
                sb=[1-Q(float(np.exp(rng.uniform(-34,-.01)))) if rng.random()<.8 else Q(float(np.exp(rng.uniform(-12,0)))) for _ in range(2)]
                st=[Q(float(x)) for x in rng.uniform(.01,1,n)]; J=[X[0]]+X[-4:-2]; jangkar+=1
                if menang(J,w,sb+st,False)[0]:
                    terjauh=max(terjauh,float((2-sum(sb))/e2))
                    if 2-sum(sb)>2100*e2: salah+=1
            if k<=al:
                ya+=1; S=next(S for S in itertools.combinations(G,k) if G.subgraph(S).number_of_edges()==0)
                if menang(X,w,[Q(1),Q(1)]+[Q(1) if v in S else h for v in G])!=(True,True): salah+=1; print('GAGAL ya',E,k)
            else:
                tidak+=1; GA=float(k*g0(1)+(n-k)*g0(h)); GB=float(k*g1(1)+(n-k)*g1(h)); f0=lambda s:8*s-1.5*s*s; f1=lambda s:8*s-3.75*s*s
                def f(s):
                    s=np.clip(s,1e-6,1)
                    return -min([.5*f0(s).sum()-GA/2+.01,-.25*f1(s).sum()+GB/4+.01]+[-.25*(f1(s[ix[a]])+f1(s[ix[c]]))+7.3125/4+.1 for a,c in E]+list(.5*f0(s)-3.625/2+.001/n))
                C=sorted((np.array(c) for c in itertools.product([.5,.75,1],repeat=n)),key=f)[:4]+[rng.uniform(.01,1,n) for _ in range(4)]
                for c0 in C:
                    r=minimize(f,c0,method='Nelder-Mead',bounds=[(1e-3,1)]*n,options=dict(maxiter=600)); top=max(top,-r.fun)
                    if menang(X,w,[Q(1),Q(1)]+[Q(float(x)) for x in np.clip(r.x,1e-3,1)])[0]: salah+=1; print('PENYANGKAL',E,k,r.x)
    print('ya',ya,'tidak',tidak,'salah',salah,'margin terbaik instance tidak',top,'| uji jangkar',jangkar,'(2-S1)/(eps^2 n) terbesar saat p menang',terjauh)
