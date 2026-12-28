"""(1) Reduksi MaxCut -> Transitivity Deletion: busur tersisa terbanyak = p|V(H)| + maxcut(H), H bebas segitiga, p daun per titik.
(2) Celah LP: digraf berorientasi acak tanpa segitiga; LP <= |A|/2, OPT = |A| - potongan berarah terbesar."""
import itertools, numpy as np, networkx as nx
from scipy.optimize import milp, LinearConstraint, Bounds
from lp_pivot_digraf import opt
rng=np.random.default_rng(3)
def maxcut(H):
    V=list(H); return max(sum((s>>V.index(a)&1)!=(s>>V.index(b)&1) for a,b in H.edges) for s in range(1<<len(V)-1))
for p,kasus in ((3,[nx.path_graph(2),nx.cycle_graph(4)]),(2,[nx.cycle_graph(5),nx.path_graph(4)])):
    for H in kasus:
        G=H.copy(); c=len(H)
        for v in list(H):
            for _ in range(p): G.add_edge(v,c); c+=1
        A={(a,b) for a,b in G.edges}|{(b,a) for a,b in G.edges}
        print('reduksi p',p,'|V(H)|',len(H),'sisa',len(A)-opt(c,A,True),'rumus',p*len(H)+maxcut(H),flush=True)
def dicut(n,A):  # x_v=1 sumber; busur tersisa z<=x_u, z<=1-x_v
    m=len(A); R=[];u=[]
    for i,(a,b) in enumerate(A):
        r=np.zeros(n+m); r[n+i]=1; r[a]=-1; R.append(r);u.append(0)
        r=np.zeros(n+m); r[n+i]=1; r[b]=1; R.append(r);u.append(1)
    c=np.r_[np.zeros(n),-np.ones(m)]
    r=milp(c,constraints=LinearConstraint(np.array(R),-np.inf,u),bounds=Bounds(0,1),integrality=np.ones(n+m),options={'time_limit':90})
    return round(-r.fun),r.status, -r.mip_dual_bound
for n,k in ((20,4),(26,5),(30,6),(36,7)):
    G=nx.Graph(); G.add_nodes_from(range(n)); E=list(itertools.combinations(range(n),2)); rng.shuffle(E)
    for a,b in E:
        if G.number_of_edges()>=n*k//2: break
        if not set(G[a])&set(G[b]) and max(G.degree(a),G.degree(b))<k: G.add_edge(a,b)
    A=[(a,b) if rng.random()<.5 else (b,a) for a,b in G.edges]
    v,s,ub=dicut(n,A); m=len(A)
    print('celah n',n,'|A|',m,'dicut',v,'(batas atas',round(ub,2),') OPT/LP >=',round((m-np.floor(ub+1e-6))/(m/2),4),flush=True)
