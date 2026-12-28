"""Rasio terburuk per tripel untuk LP-PIVOT berarah (transitivity editing).
Peubah: d untuk 6 pasangan terurut pada tiga titik, tanda + (busur) atau - (bukan busur).
Pivot p: masukkan q ke Out(p) berpeluang f(d_pq), ke In(p) berpeluang f(d_qp), saling bebas.
Biaya dan LP hanya dihitung pada pasangan di hadapan pivot (pasangan pivot diperiksa terpisah)."""
import itertools, sys, numpy as np
from scipy.optimize import minimize
P=[(0,1),(1,0),(0,2),(2,0),(1,2),(2,1)]; ix={p:i for i,p in enumerate(P)}
def evaluasi(d,sg,f):
    q=[f(d[i],sg[i]) for i in range(6)]   # peluang masuk
    C=L=0.0
    for p in range(3):
        o=[x for x in range(3) if x!=p]
        for j,k in (o,o[::-1]):
            tambah=q[ix[j,p]]*q[ix[p,k]]
            I=q[ix[p,j]]*(1-q[ix[p,k]]); II=q[ix[k,p]]*(1-q[ix[j,p]])
            hapus=I+II-I*II
            e=ix[j,k]; plus=sg[e]
            C+=hapus if plus else tambah
            L+=(tambah+hapus)*(d[e] if plus else 1-d[e])
    return C,L
skema={
 'ambang':lambda d,s:1.0 if d<0.5 else 0.0,
 'linear':lambda d,s:1-d,
 'chawla':lambda d,s:(1.0 if d<.19 else 0.0 if d>=.5095 else 1-((d-.19)/(.5095-.19))**2) if s else 1-d,
}
def cons(d):
    r=[]
    for j,l,k in itertools.permutations(range(3)): r.append(d[ix[j,l]]+d[ix[l,k]]-d[ix[j,k]])
    return np.array(r)
if __name__=='__main__':
    # kisi: semua d kelipatan 1/m (ditambah titik tepat di bawah 1/2 untuk ambang)
    for nama,f in skema.items():
        m=10; kisi=[i/m for i in range(m+1)]+([0.4999] if nama=='ambang' else [.19,.5095,.509])
        best=(0,None)
        D=np.array(list(itertools.product(kisi,repeat=6)))
        ok=np.ones(len(D),bool)
        for j,l,k in itertools.permutations(range(3)): ok&=D[:,ix[j,l]]+D[:,ix[l,k]]-D[:,ix[j,k]]>=-1e-9
        D=D[ok]
        F={s:np.vectorize(lambda x:f(x,s))(np.array(kisi)) for s in(0,1)}
        inv={v:i for i,v in enumerate(kisi)}; Didx=np.vectorize(inv.get)(D)
        for sg in itertools.product((0,1),repeat=6):
            q=np.stack([F[sg[i]][Didx[:,i]] for i in range(6)],1); C=np.zeros(len(D));L=np.zeros(len(D))
            for p in range(3):
                o=[x for x in range(3) if x!=p]
                for j,k in (o,o[::-1]):
                    t=q[:,ix[j,p]]*q[:,ix[p,k]]; I=q[:,ix[p,j]]*(1-q[:,ix[p,k]]); II=q[:,ix[k,p]]*(1-q[:,ix[j,p]])
                    h=I+II-I*II; e=ix[j,k]
                    C+=h if sg[e] else t; L+=(t+h)*(D[:,e] if sg[e] else 1-D[:,e])
            r=np.where(C>1e-9,C/np.maximum(L,1e-12),0); i=r.argmax()
            if r[i]>best[0]: best=(r[i],(D[i].tolist(),sg))
        print(nama,'kisi',len(D),'rasio',best,flush=True)
        if nama!='ambang':
            rng=np.random.default_rng(1); b2=best[0];arg=None
            for t in range(400):
                sg=best[1][1] if t%2 else tuple(rng.integers(0,2,6)); x0=np.clip(np.array(best[1][0])+rng.normal(0,.2,6),0,1) if t%2 else rng.random(6)
                def g(x):
                    C,L=evaluasi(x,sg,f); return -C/max(L,1e-6)
                try: s=minimize(g,x0,bounds=[(0,1)]*6,constraints={'type':'ineq','fun':cons},method='SLSQP')
                except Exception: continue
                if cons(s.x).min()>-1e-7 and -s.fun>b2: b2=-s.fun;arg=(s.x.round(4).tolist(),sg)
            print('  pencarian lokal',b2,arg,flush=True)
