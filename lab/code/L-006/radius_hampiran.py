"""Uji Teorema 8 (radius umpan tak terhampiri) dengan aritmetika rasional.
Pakai: python3 radius_hampiran.py"""
import itertools, random
from fractions import Fraction as Fr
from math import ceil
import networkx as nx, numpy as np, sympy as sp
from scipy.optimize import minimize

h0=lambda s:s+s*s
h1=lambda s:s+3*s*s

def buat(G,k,rho0,R):
    n=G.number_of_nodes(); sg=1/(1+Fr(rho0)); tau=1/(1+Fr(R)); D=1-sg
    z=Fr(1,ceil(90/tau**3)); eps=Fr(1,ceil(400*n*n/(z*tau*D))); eta=D*D/200
    q1=z*(3-z)/(2*(1+z*z)); q2=Fr(1,2)-z*(1+3*z)/(2*(1+z*z))
    H0=k*h0(Fr(1))+(n-k)*h0(sg); H1=k*h1(Fr(1))+(n-k)*h1(sg)
    H=Fr(1,2); x=eps**2*n
    alt=[('jangkar',None,(q1,q2+x),[H]*n)]
    def kendala(nm,r,t): alt.append((nm,r,(Fr(0),H-eps**2*r/6),t))
    kendala('A',-(H0+eta),[Fr(0)]*n)
    kendala('B',H1-eta,[Fr(1)]*n)
    for v in range(n): kendala('L',h1(sg)-eta/n,[Fr(1) if u==v else H for u in range(n)])
    for a,b in G.edges: kendala('sisi',-(h0(Fr(1))+h0(sg)+D),[Fr(0) if u in(a,b) else H for u in range(n)])
    alt+= [('bantu',None,(Fr(1),Fr(0)),[Fr(1)]*n),('bantu',None,(Fr(0),Fr(1)),[Fr(1)]*n)]
    w2=[Fr(1),Fr(1)]+[eps**2]*n
    return dict(n=n,sg=sg,tau=tau,D=D,z=z,eps=eps,eta=eta,q=(q1,q2),alt=alt,w2=w2,p=[Fr(0),H]+[H]*n)

def NM(w2,t,s):
    return sum(w*(1-a*b)**2 for w,a,b in zip(w2,t,s)), sum(w*(a*b)**2 for w,a,b in zip(w2,t,s))
def selisih(I,s):
    """(N_i-cM_i)-(N_p-cM_p) untuk semua i; p menang bila semuanya negatif."""
    Np,Mp=NM(I['w2'],I['p'],s); c=Np/Mp
    return [(a[0],a[1],a[3],(lambda N,M:N-c*M)(*NM(I['w2'],list(a[2])+a[3],s))) for a in I['alt']]

if __name__=='__main__':
    random.seed(1); np.random.seed(1)
    z,s1,s2=sp.symbols('z s1 s2')
    q1=z*(3-z)/(2*(1+z**2)); q2=sp.Rational(1,2)-z*(1+3*z)/(2*(1+z**2))
    print('identitas jangkar:',sp.simplify(q1+2*q1**2+q2+2*q2**2-1)==0)
    # F >= (z/2)(2-s1-s2)
    for R in (1,3,10,100):
        tau=1/(1+R); zz=1/ceil(90/tau**3); a=zz*(3-zz)/(2*(1+zz**2)); d=zz*(1+3*zz)/(2*(1+zz**2)); b=.5-d
        g=np.unique(np.concatenate([np.linspace(tau,1,1201),np.geomspace(tau,1,1201)])); S1,S2=np.meshgrid(g,g)
        F=-2*S1*a+2*S2*d+4*(2-S2)*d*(1-d)-4*(2-S2)*S1**2/S2**2*a*a
        # nilai pada (1,1) nol; bandingkan nisbah
        U=2-S1-S2; m=U>1e-9
        print('R',R,'min F/((z/2)(2-s1-s2)) =',(F[m]/(zz/2*U[m])).min())
    ya=tdk=0; galat=0; buruk=1e9; gagal=0
    for rho0,R in ((1,3),(1,50),(Fr(1,4),10),(3,100),(1,1000)):
        for G0 in nx.graph_atlas_g():
            n=G0.number_of_nodes()
            if n<2 or n>4: continue
            G=nx.convert_node_labels_to_integers(G0)
            al=max(len(c) for c in nx.find_cliques(nx.complement(G)))
            for k in range(1,n+1):
                I=buat(G,k,rho0,R); sg=I['sg']
                Lam=26*I['eps']**2*n/(I['z']*I['tau'])
                assert 21*Lam*n<I['eta']/n
                # galat linearisasi pada s acak di daerah yang tersisa
                for _ in range(3):
                    u=Fr(random.randint(0,1000),1000)
                    s=[1-Lam*u,1-Lam*(1-u)]+[I['tau']+(1-I['tau'])*Fr(random.randint(0,1000),1000) for _ in range(n)]
                    for nm,r,t,dv in selisih(I,s):
                        if r is None: 
                            if nm=='bantu': assert dv<0
                            continue
                        lin=r-sum(2*a*(b-Fr(1,2))+4*a*a*(b*b-Fr(1,4)) for a,b in zip(s[2:],t))
                        galat=max(galat,float(abs(dv/I['eps']**2-lin)/(21*Lam*n)))
                if k<=al:
                    S=next(c for c in itertools.combinations(range(n),k) if not G.subgraph(c).number_of_edges())
                    s=[Fr(1),Fr(1)]+[Fr(1) if v in S else sg for v in range(n)]
                    if all(d[3]<0 for d in selisih(I,s)): ya+=1
                    else: gagal+=1
                else:
                    tdk+=1; f=lambda v:float(v); tau=f(I['tau']); e=f(I['eta'])
                    H0=k*2+(n-k)*f(h0(sg)); H1=k*4+(n-k)*f(h1(sg)); D=f(I['D']); sf=f(sg); E=list(G.edges)
                    def V(y):
                        y=np.clip(y,tau,1)
                        return max([h0(y).sum()-H0-e,H1-e-h1(y).sum()]+[h1(sf)-e/n-h1(a) for a in y]+[h0(y[a])+h0(y[b])-2-h0(sf)-D for a,b in E])
                    for st in list(itertools.product((sf,1.),repeat=n))+[np.random.uniform(tau,1,n) for _ in range(4)]:
                        r=minimize(V,np.array(st,float),method='Nelder-Mead',options=dict(maxiter=400))
                        buruk=min(buruk,r.fun/D**2)
    print('ya menang (eksak):',ya,'gagal:',gagal,'| tidak:',tdk,'pelanggaran terkecil / D^2:',buruk)
    print('galat linearisasi terbesar / batas 21*Lam*n:',galat)
