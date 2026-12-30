"""Uji Teorema 6 (penempatan lewat pembulatan bertingkat) dan Proposisi 7 (batas bawah semua r)."""
import numpy as np, sys
from math import sqrt
rng=np.random.default_rng(3)
def tanda(V):                       # penyeimbang heuristik (potensial cosh), pengganti algoritma Komlos
    s=np.zeros(V.shape[0]); e=np.zeros(V.shape[1],int); lam=1.0
    for i in rng.permutation(V.shape[1]):
        v=V[:,i]; e[i]=-1 if np.sinh(np.clip(lam*s,-30,30))@v>0 else 1; s+=e[i]*v
    return e
def bulat(A,kelas,p,B=20):          # x in {0,1}, jumlah tiap kelas tepat; kelas=[(indeks,m1)]
    q=np.zeros(A.shape[1],np.int64)
    for C,m1 in kelas:
        t=(m1<<B); d,s=divmod(t,len(C)); q[C]=d; q[C[:s]]+=1
    for b in range(B):
        ps=[]
        for C,_ in kelas:
            O=[u for u in C if (q[u]>>b)&1]; assert len(O)%2==0
            O=list(rng.permutation(O)); ps+=list(zip(O[::2],O[1::2]))
        if ps:
            V=np.array([(A[:,u]-A[:,v])*p[u] for u,v in ps]).T; V=V/max(1e-12,np.linalg.norm(V,axis=0).max())
            for (u,v),e in zip(ps,tanda(V)): q[u]+=e<<b; q[v]-=e<<b
    assert set(np.unique(q))<={0,1<<B}
    return q>>B
def tempat(A,a):
    a=np.sort(np.asarray(a,float)); n=len(a); kl=[(np.arange(n),0,n,a[0],a[-1])]; lvl=[]
    f=np.full(n,a.mean())
    while any(a[i]!=a[j-1] for _,i,j,_,_ in kl):
        baru=[]; pecah=[]; p=np.zeros(n)
        for P,i,j,lo,hi in kl:
            if a[i]==a[j-1]: baru.append((P,i,j,lo,hi)); continue
            while True:
                mid=(lo+hi)/2; c=i+int(np.searchsorted(a[i:j],mid,side='right'))
                if c==j: hi=mid
                elif c==i: lo=mid
                else: break
            pecah.append((P,i,j,c,lo,mid,hi)); p[P]=a[c:j].mean()-a[i:c].mean()
        x=bulat(A,[(P,j-c) for P,i,j,c,*_ in pecah],p); f0=f.copy()
        for P,i,j,c,lo,mid,hi in pecah:
            A1=P[x[P]==1]; A0=P[x[P]==0]; assert len(A1)==j-c
            f[A1]=a[c:j].mean(); f[A0]=a[i:c].mean(); baru+=[(A0,i,c,lo,mid),(A1,c,j,mid,hi)]
        lvl.append(abs(A@(f-f0)).max()); kl=baru
    assert np.allclose(np.sort(f),a); w=A@f; return w.max()-w.min(),lvl
def pohon(q):                       # himpunan selisih Singer untuk q prima, lewat pencarian F_q^3
    from itertools import product
    v=q*q+q+1
    def mul(x,y,c):
        z=[0]*5
        for i in range(3):
            for j in range(3): z[i+j]+=x[i]*y[j]
        for d in (4,3):
            t=z[d]
            for i in range(3): z[d-3+i]+=t*c[i]
        return tuple(k%q for k in z[:3])
    for c in product(range(q),repeat=3):
        if c[0]==0: continue
        x=(1,0,0); D=[]; ok=True
        for i in range(v):
            if x[2]==0: D.append(i)
            if i and x[1]==0 and x[2]==0: ok=False; break
            x=mul(x,(0,1,0),c)
        if ok and len(D)==q+1: 
            h=abs(np.fft.fft(np.bincount(D,minlength=v)))[1:]
            if np.allclose(h,sqrt(q)): return v,D
if __name__=='__main__':
    print('Proposisi 7: sigma/sqrt(r) terkecil, D (Singer) + s geseran acak')
    pr=[p for p in range(2,90) if all(p%d for d in range(2,p))]; tab={q:pohon(q) for q in pr}
    has=[]
    for r in range(3,90):
        q=max(p for p in pr if p+1<=r); v,D=tab[q]; s=r-q-1; sisa=np.setdiff1d(np.arange(v),D); best=0
        for _ in range(200 if s else 1):
            S=rng.choice(sisa,s,replace=False); h=abs(np.fft.fft(np.bincount(np.r_[D,S].astype(int),minlength=v)))[1:].min(); best=max(best,h/sqrt(r))
        has.append((round(best,3),r,s))
    print('r=3..89: tiga terkecil',sorted(has)[:3],' median',sorted(has)[len(has)//2])
    print('Teorema 6: sebaran/(R sqrt r) dengan penyeimbang heuristik')
    for q in (3,7,13):
        v,D=tab[q]; B=np.array([[int((i+j)%v in set(D)) for j in range(v)] for i in range(v)]); O=0*B
        A=np.block([[O,B],[B.T,O]]).astype(float)
        for salin in (1,3):
            AA=np.kron(np.eye(salin),A); n=len(AA)
            for nama,a in (('1..n',np.arange(1,n+1)),('geometrik',2.0**-np.arange(n)),('acak',rng.random(n)**3)):
                s,l=tempat(AA,a); print(f' r={q+1:3d} n={n:5d} {nama:10s} {s/((max(a)-min(a))*sqrt(q+1)):.3f}  taraf={len(l)}  geseran/taraf',[round(z/((max(a)-min(a))*sqrt(q+1)),2) for z in l[:5]])
