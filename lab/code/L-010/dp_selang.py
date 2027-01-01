"""L-010, Lema 10 dan Teorema 11: untuk gamma tetap, opini dipotong ke jendela [gamma-eps, gamma+eps],
lalu pakar hanya diturunkan (atau, lewat pencerminan, hanya dinaikkan) sampai OWA(x) <= gamma.
Pemrograman dinamis selang atas taraf; biaya pakar sembarang.
F(i,j,th,e): garis depan Pareto (biaya, J) untuk taraf i..j, semua ambang >= th, e pakar luar yang tetap turun."""
import numpy as np
from functools import lru_cache
def pareto(L):
    L.sort(); out=[]; b=np.inf
    for c,J in L:
        if J<b-1e-13: out.append((c,J)); b=J
    return out
def owa(x,w): return float(np.sort(x)[::-1]@w)
def clip(o,g,eps): return np.clip(o,g-eps,g+eps)
def dp_turun(op,c,w,lo,T,cuts=(),fl=None):
    """min sum c_k(op_k-x_k), lo<=x<=op, x_k pada titik patah, OWA(x)<=T. fl: pembulatan biaya (opsional)."""
    fl=fl or (lambda z:z)
    n=len(op); W=np.r_[0,np.cumsum(w)]
    B=sorted({round(float(v),13) for v in op if v>lo+1e-12}|{round(float(v),13) for v in cuts if lo+1e-12<v<max(op)},reverse=True)
    m=len(B)
    if m==0: return 0.0 if lo<=T+1e-10 else np.inf
    E=B+[lo]; M=[int(np.sum(op>=b-1e-12)) for b in B]
    rk=np.argsort(np.argsort(c,kind='stable'),kind='stable')+1
    st=[min((i for i in range(m) if abs(B[i]-op[k])<1e-11),default=None) for k in range(n)]
    act=[k for k in range(n) if st[k] is not None]
    @lru_cache(None)
    def F(i,j,th,e):
        if i>j: return ((0.0,0.0),)
        res=[]
        for s in range(i,j+1):
            for t in range(th,n+1):
                if t>th and not any(rk[k]==t and i<=st[k]<=j for k in act): continue
                fix=fl(sum(c[k]*(E[st[k]]-E[j+1]) for k in act if i<=st[k]<=j and th<rk[k]<=t))
                p=e+sum(1 for k in act if i<=st[k]<=s and rk[k]<=t)
                Js=(E[s]-E[s+1])*W[M[s]-p]
                for a,x in F(i,s-1,t,e):
                    for b,y in F(s+1,j,t,p): res.append((fix+a+b,Js+x+y))
        return tuple(pareto(res))
    return min((a for a,J in F(0,m-1,0,0) if lo+J<=T+1e-10),default=np.inf)
def nilai(o,c,w,eps,g,cuts=(),fl=None):
    """V(gamma): biaya potong + gerak satu arah; kasus naik lewat x->1-x dan bobot dibalik."""
    op=clip(o,g,eps); K=float(c@np.abs(o-op)); d=owa(op,w)-g
    if abs(d)<1e-10: return K,0
    if d>0: return K+dp_turun(op,c,w,max(g-eps,0),g,cuts,fl),-1
    return K+dp_turun(1-op,c,w[::-1],max(1-g-eps,0),1-g,[1-z for z in cuts],fl),1
