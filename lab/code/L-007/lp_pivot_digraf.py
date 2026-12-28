"""LP-PIVOT deterministik/acak untuk Transitivity Deletion (rasio 2) dan Transitivity Editing (rasio 4).
Ambang 1/2; keputusan bersifat tetap. Diperiksa: keputusan tidak pernah bertentangan, hasil transitif,
harapan eksak biaya (semua urutan pivot, n<=5) dan versi deterministik terhadap LP, serta OPT eksak (MILP)."""
import itertools, sys, numpy as np
from scipy.optimize import linprog, milp, LinearConstraint, Bounds
def model(n,A,hapus):
    P=[(i,j) for i in range(n) for j in range(n) if i!=j]; ix={p:i for i,p in enumerate(P)}
    R=[]
    for i,j,k in itertools.permutations(range(n),3):
        r=np.zeros(len(P)); r[ix[i,k]]=1; r[ix[i,j]]=-1; r[ix[j,k]]=-1; R.append(r)
    c=np.array([1.0 if p in A else (0.0 if hapus else -1.0) for p in P]); k0=0 if hapus else len(P)-len(A)
    lo=np.array([1.0 if hapus and p not in A else 0.0 for p in P])
    return P,ix,np.array(R),c,k0,lo
def lp(n,A,hapus,rng=None):
    P,ix,R,c,k0,lo=model(n,A,hapus)
    r=linprog(c,A_ub=R,b_ub=np.zeros(len(R)),bounds=list(zip(lo,np.ones(len(P)))),method='highs')
    return r.fun+k0,{p:r.x[ix[p]] for p in P}
def opt(n,A,hapus):
    P,ix,R,c,k0,lo=model(n,A,hapus)
    r=milp(c,constraints=LinearConstraint(R,-np.inf,0),bounds=Bounds(lo,np.ones(len(P))),integrality=np.ones(len(P)))
    return round(r.fun+k0)
class Bentrok(Exception): pass
def langkah(p,V,d,st):
    """kembalikan keputusan baru pada pivot p"""
    masuk=lambda e: st.get(e, d[e]<0.5-1e-9)
    O={k for k in V if k!=p and masuk((p,k))}; I={k for k in V if k!=p and masuk((k,p))}
    baru={}
    def put(e,v):
        lama=st.get(e,baru.get(e))
        if lama is None: baru[e]=v
        elif lama!=v: raise Bentrok((e,p))
    for k in V:
        if k!=p: put((p,k),k in O); put((k,p),k in I)
    for x in V:
        for y in V:
            if len({x,y,p})<3: continue
            if x in I and y in O: put((x,y),True)
            if x in O and y not in O: put((x,y),False)
            if y in I and x not in I: put((x,y),False)
    return baru
def biaya(b,A): return sum((e in A)!=v for e,v in b.items())
def lpb(b,A,d): return sum(d[e] if e in A else 1-d[e] for e in b)
def cek(n,A,st,hapus):
    G={e for e,v in st.items() if v}; assert len(st)==n*(n-1)
    assert all((i,k) in G for i,j in G for a,k in G if a==j and k!=i),'tidak transitif'
    if hapus: assert G<=A,'menambah busur'
    return len(G^A)
def harapan(V,d,st,A):
    if len(V)<2: return 0.0
    s=0
    for p in V:
        b=langkah(p,V,d,st); s+=biaya(b,A)+harapan(V-{p},d,{**st,**b},A)
    return s/len(V)
def determ(n,A,d,rho):
    V=frozenset(range(n)); st={}
    while len(V)>1:
        c=[]
        for p in V:
            b=langkah(p,V,d,st); c.append((biaya(b,A)-rho*lpb(b,A,d),p,b))
        m=min(c,key=lambda t:t[0]); assert m[0]<1e-6,('derandomisasi gagal',m[0]); st.update(m[2]); V=V-{m[1]}
    return st
if __name__=='__main__':
    rng=np.random.default_rng(7)
    for hapus,rho in((True,2),(False,4)):
        for n,N in((4,1200),(5,400),(8,150),(12,30)):
            mE=mD=mg=mDo=0;sama=0
            for t in range(N):
                pr=rng.uniform(.15,.85); A={(i,j) for i in range(n) for j in range(n) if i!=j and rng.random()<pr}
                if t%3==0: # urutan total terganggu
                    A={(i,j) for i in range(n) for j in range(n) if i!=j and (i<j)!=(rng.random()<.2)}
                L,d=lp(n,A,hapus); o=opt(n,A,hapus)
                # titik LP layak lain (bukan optimum): rata-rata dengan 1/2, untuk menguji pembulatan
                for dd in ([d] if t%2 else [d,{e:(1.0 if hapus and e not in A else .5*v+.25) for e,v in d.items()}]):
                    if any(dd[i,k]>dd[i,j]+dd[j,k]+1e-7 for i,j,k in itertools.permutations(range(n),3)): continue
                    LL=sum(dd[e] if e in A else 1-dd[e] for e in dd)
                    if n<=5 and LL>1e-9:
                        E=harapan(frozenset(range(n)),dd,{},A); mE=max(mE,E/LL); assert E<=rho*LL+1e-6
                    st=determ(n,A,dd,rho); b=cek(n,A,st,hapus)
                    if LL>1e-9: mD=max(mD,b/LL)
                    if dd is d and o: mDo=max(mDo,b/o); sama+=b==o
                if L>1e-9: mg=max(mg,o/L)
            print('hapus' if hapus else 'sunting',f'n={n} N={N} E/LP={mE:.4f} det/LP={mD:.4f} det/OPT={mDo:.4f} OPT/LP={mg:.4f} det=OPT:{sama}',flush=True)
