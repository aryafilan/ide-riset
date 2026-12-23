"""Uji Teorema 10 (celah 1/(80k)) dan Lema 12a (pembulatan bergantung). Bukan bukti; hanya mencari pelanggaran."""
import itertools, numpy as np, networkx as nx
from scipy.optimize import minimize
rng=np.random.default_rng(1)
def inst(G,k):
    n=G.number_of_nodes(); X=[[1]*k+[0]*n]
    for i,j in G.edges():
        r=[.5]*(k+n); r[0]=0; r[k+i]=r[k+j]=1; X.append(r)
    for j in range(n): r=[0.]*(k+n); r[k+j]=1; X.append(r)
    return np.array(X,float)
def C(X,w):
    a=np.sqrt((X*w)**2@np.ones(len(w))); b=np.sqrt(((1-X)*w)**2@np.ones(len(w))); return a/(a+b)
def alpha(G): return max(len(c) for c in nx.find_cliques(nx.complement(G)))
worst=9; yes=no=0
for _ in range(120):
    n=int(rng.integers(3,8)); G=nx.gnp_random_graph(n,rng.uniform(.3,.9),seed=int(rng.integers(1e9)))
    if not G.number_of_edges(): continue
    a=alpha(G); k=int(rng.integers(2,n+1)); X=inst(G,k); al=1/(2*k)
    if a>=k:
        T=next(c for c in nx.find_cliques(nx.complement(G)) if len(c)>=k)[:k]
        w=np.r_[np.full(k,al),[al if j in T else 0 for j in range(n)]]
        assert C(X,w).max()<=.5+1e-12; yes+=1; continue
    no+=1; best=9
    for s in range(12):
        p=rng.random(n)
        if s%2==0: p=np.zeros(n); p[rng.permutation(n)[:k]]=1; p=np.clip(p+rng.normal(0,.05,n),0,1)
        p=np.clip(p*k/p.sum(),0,1)
        f=lambda z:C(X,np.r_[np.full(k,al),z[:-1]*al])
        r=minimize(lambda z:z[-1],np.r_[p,.6],bounds=[(0,1)]*n+[(0,1)],method='SLSQP',options={'maxiter':200},
          constraints=[{'type':'eq','fun':lambda z:z[:-1].sum()-k},{'type':'ineq','fun':lambda z:z[-1]-f(z)}])
        z=np.clip(r.x,0,1)
        if abs(z[:-1].sum()-k)<1e-7: best=min(best,f(z).max()-.5)
    worst=min(worst,best*80*k); assert best>=1/(80*k)-1e-9,(G.edges,k,best)
print("Teorema 10: ya",yes,"tidak",no,"rasio celah terkecil terhadap 1/(80k):",round(worst,2))
def bulat(al,be,x):
    x=x.copy(); a=be-al
    while True:
        F=[j for j in range(len(x)) if 1e-12<x[j]<1-1e-12]
        if len(F)<2: return x
        i,j=F[:2]; s1=min((1-x[i])*a[i],x[j]*a[j]); s2=min(x[i]*a[i],(1-x[j])*a[j])
        s=s1 if rng.random()<s2/(s1+s2) else -s2
        x[i]+=s/a[i]; x[j]-=s/a[j]
for m in (2,20,200):
  for n in (50,200,800):
    q=[];sumerr=0
    for _ in range(30):
        al=rng.random(n)*rng.integers(0,2,n); be=al+rng.random(n)*2+.01; x=rng.random(n)
        t=(al+x*(be-al)).sum(); al/=t; be/=t
        u=al**2+x*(be**2-al**2); X=rng.random((m,n))
        X[:m//2]=rng.integers(0,2,(m//2,n))
        A=np.sqrt(X**2@u);B=np.sqrt((1-X)**2@u); y=bulat(al,be,x); w=al+y*(be-al); sumerr=max(sumerr,abs(w.sum()-1))
        d=be.max()/np.sqrt(u.sum()); q.append(np.abs(C(X,w)-A/(A+B)).max()/(d*np.sqrt(np.log(2*m)+1)))
    print(f"Lema 12a: m={m} n={n} delta~{d:.3f} galat maks/(delta*akar(log 2m+1)) = {max(q):.3f}, galat jumlah {sumerr:.1e}")
