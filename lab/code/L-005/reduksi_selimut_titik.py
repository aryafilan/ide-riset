"""L-005, Proposisi 4: reduksi selimut titik -> revisi paling sedikit (k=2, theta=1) tanpa UGC.
Untuk graf G, orientasi sembarang, gadget k=2 dengan H=M=tau(G)+1.
Diperiksa: (a) OPT pada toleransi 1 = tau(G); (b) OPT pada toleransi 1+delta >= tau(G) untuk delta<1/7;
(c) dari solusi optimum pada toleransi 1+delta, himpunan S (pasangan v-v+ yang dilanggar) adalah selimut titik.
Juga dicatat delta pertama tempat (b) gagal pada beberapa graf, sebagai pembanding batas 1/7 yang longgar.
"""
import sys, random, itertools
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy.sparse import lil_matrix, csr_matrix
sys.path.insert(0, __file__.rsplit('/',1)[0])
from revisi_paling_sedikit import gadget
E=1e-7

def eksak_tol(a,t,R=6,tl=300):
    n=len(a); P=[(i,j) for i in range(n) for j in range(i+1,n)]
    mx=max(abs(a[i][j]) for i,j in P); M=R+mx+t
    A=lil_matrix((2*len(P),n+len(P))); ub=[]
    for r,(i,j) in enumerate(P):
        for s,z in ((2*r,1),(2*r+1,-1)):
            A[s,j]=z; A[s,i]=-z; A[s,n+r]=-M; ub.append(t+z*a[i][j])
    lo=np.r_[[-R]*n,[0]*len(P)]; hi=np.r_[[R]*n,[1]*len(P)]; lo[0]=hi[0]=0
    s=milp(np.r_[[0]*n,[1]*len(P)],constraints=LinearConstraint(csr_matrix(A),-np.inf,ub),
           integrality=np.r_[[0]*n,[1]*len(P)],bounds=Bounds(lo,hi),options=dict(time_limit=tl))
    assert s.status==0, s.message
    return round(s.fun), s.x[:n]

def tau(nv,E_):
    for r in range(nv+1):
        for X in itertools.combinations(range(nv),r):
            if all(u in X or v in X for u,v in E_): return r

def main():
    rng=random.Random(11); kasus=0
    graf=[(2,[(0,1)]),(3,[(0,1),(1,2),(0,2)]),(3,[(0,1),(1,2)]),(4,[(0,1),(1,2),(2,3),(3,0)]),
          (4,[(0,1),(0,2),(0,3)]),(4,[(0,1),(2,3)]),(4,[(i,j) for i in range(4) for j in range(i+1,4)])]
    for _ in range(5):
        nv=rng.randint(3,5); E_=[(u,v) for u in range(nv) for v in range(u+1,nv) if rng.random()<.5]
        if E_: graf.append((nv,E_))
    for nv,E_ in graf:
        B=[(u,v) if rng.random()<.5 else (v,u) for u,v in E_]   # orientasi sembarang
        t=tau(nv,E_); a=gadget(nv,B,2,t+1,t+1)
        o1,_=eksak_tol(a,1+E)
        ob,x=eksak_tol(a,1+0.14)
        ix=lambda typ,v: v if typ=='in' else nv+v
        S={v for v in range(nv) if abs(a[ix('in',v)][ix('out',v)]-(x[ix('out',v)]-x[ix('in',v)]))>1.14+1e-6}
        selimut=all(u in S or v in S for u,v in E_)
        print('titik',nv,'sisi',len(E_),'unsur',len(a),'tau',t,'OPT(1)',o1,'OPT(1.14)',ob,'S selimut',selimut)
        assert o1==t and ob>=t and (ob>=t+1 or selimut); kasus+=1
        if (nv,E_)==(2,[(0,1)]) or (nv,E_)==(3,[(0,1),(1,2),(0,2)]):
            for d in (0.18,0.2,0.22,0.3):
                print('   delta',d,'OPT',eksak_tol(a,1+d)[0])
    print(kasus,'graf lolos')
if __name__=='__main__':
    main()
