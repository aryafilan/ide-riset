"""Batas per tripel untuk ambang 1/2 (hapus: 2, sunting: 4), kisi memuat titik di dekat 1/2 dan 1;
serta varian urutan parsial (d_ij+d_ji>=1) pada digraf acak."""
import itertools, numpy as np
from rasio_tripel import P, ix, evaluasi, skema
f=skema['ambang']; e=1e-4
kisi=[0,.1,.25,.4,.5-e,.5,.6,.75,.9,1-2*e,1]
def semua(hapus):
    best=(0,None);n=0
    for d in itertools.product(kisi,repeat=6):
        if any(d[ix[j,k]]>d[ix[j,l]]+d[ix[l,k]]+1e-9 for j,l,k in itertools.permutations(range(3))): continue
        n+=1
        # tanda terburuk ditentukan per pasangan: hitung (C,L) untuk tiap pasangan dan tiap tanda
        q=[f(x,1) for x in d]; pil=[]
        for i,(j,k) in enumerate(P):
            p=3-j-k; t=q[ix[j,p]]*q[ix[p,k]]; I=q[ix[p,j]]*(1-q[ix[p,k]]); II=q[ix[k,p]]*(1-q[ix[j,p]]); h=I+II-I*II
            o=[(h,(t+h)*d[i])]
            if hapus:
                if d[i]==1: o.append((t,0.0))   # bukan busur: d=1
            else: o.append((t,(t+h)*(1-d[i])))
            pil.append(o)
        for s in itertools.product(*pil):
            C=sum(x[0] for x in s); L=sum(x[1] for x in s)
            if C>0:
                r=C/L if L>1e-12 else 9e9
                if r>best[0]: best=(r,(d,s))
    return n,best
import lp_pivot_digraf as M
from scipy.optimize import linprog, milp, LinearConstraint, Bounds
def parsial(n,A,hapus):
    Q,jx,R,c,k0,lo=M.model(n,A,hapus); S=[]
    for i,j in itertools.combinations(range(n),2):
        r=np.zeros(len(Q)); r[jx[i,j]]=r[jx[j,i]]=-1; S.append(r)
    R=np.vstack([R,S]); u=np.r_[np.zeros(len(R)-len(S)),-np.ones(len(S))]
    r=linprog(c,A_ub=R,b_ub=u,bounds=list(zip(lo,np.ones(len(Q)))),method='highs')
    o=milp(c,constraints=LinearConstraint(R,-np.inf,u),bounds=Bounds(lo,1),integrality=np.ones(len(Q)))
    return r.fun+k0,{p:r.x[jx[p]] for p in Q},round(o.fun+k0)
if __name__=='__main__':
    for h in (True,False): print('tripel','hapus' if h else 'sunting',semua(h),flush=True)
    rng=np.random.default_rng(11)
    for h,rho in((True,2),(False,4)):
        for n,N in((4,500),(5,200),(9,60)):
            mr=0
            for t in range(N):
                p=rng.uniform(.2,.9); A={(i,j) for i in range(n) for j in range(n) if i!=j and rng.random()<p}
                L,d,o=parsial(n,A,h); st=M.determ(n,A,d,rho); b=M.cek(n,A,st,h)
                assert not any(st[i,j] and st[j,i] for i,j in itertools.combinations(range(n),2)),'tidak antisimetris'
                assert b<=rho*L+1e-6
                if o: mr=max(mr,b/o)
            print('urutan parsial','hapus' if h else 'sunting',n,N,'det/OPT',round(mr,4),flush=True)
