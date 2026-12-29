"""Teorema 16: harga linearisasi terburuk pada trapesium ialah r = 5 - 2 sqrt 2.
(1) contoh batas bawah, (2) wakil dari bukti batas atas pada indeks acak dan indeks yang mendekati contoh,
(3) pemeriksaan pertidaksamaan kunci, termasuk kappa2 <= kappa1 pada data acak."""
import numpy as np
r=5-2*2**.5; rng=np.random.default_rng(5)
def F0(x,f,k):   # median{m,u,u*}: wajar dan setangkup
    a,b,c,d=x; m=(b+c)/2
    u=max((1-f)*a+f*d,(1-k)*a+k*c); v=min((1-f)*d+f*a,(1-k)*d+k*b)
    return sorted((m,u,v))[1]
print("r =",r); k=2**-.5; c0=1/k-1
for f in(.1,.01,1e-3,1e-5):
    s,t=2**.5*f,(2-2**.5)*f
    w=[1-t-(s-t)/c0,(s-t)/c0,t]; X=[(0,0,0,1),(0,0,c0,1),(0,1,1,1)]
    assert np.allclose(sum(wi*np.array(x) for wi,x in zip(w,X)),(0,t,s,1)) and min(w)>=0
    print("  f",f,"batas bawah harga",sum(wi*F0(x,f,k) for wi,x in zip(w,X))/F0((0,t,s,1),f,k))
import sys
M=int(sys.argv[1]) if len(sys.argv)>1 else 250; J=int(sys.argv[2]) if len(sys.argv)>2 else 4000
C=np.unique(np.r_[0,np.geomspace(1e-8,1,M),1-np.geomspace(1e-4,.5,M//4)])
def acak():
    if rng.random()<.5:   # dekat contoh batas bawah, dengan beberapa kemiringan
        n=rng.integers(1,4); f=10**rng.uniform(-6,-.4); ks=np.sort(rng.uniform(.5,1,n)); d=10**rng.uniform(-6,-.4,n)
        d=[f]+[max(f,min(q,1-kk)) if rng.random()<.6 else 0 for q,kk in zip(d,ks)][1:]
        W=[[1-f,0,0,f]]+[[max(0,1-kk-q),0,min(kk,1-q),q] for q,kk in zip(d,ks)]; W=np.array(W)
        def G(x):
            x=np.asarray(x,float);u=(x@W.T).max(-1);y=-x[...,::-1];v=-(y@W.T).max(-1)
            return np.sort(np.stack([(x[...,1]+x[...,2])/2,u,v],-1),-1)[...,1]
        return G
    K=[np.array([(lambda w:w/w.sum())(rng.random(4)**rng.choice([1,6,30])+1e-9) for _ in range(rng.integers(1,4))]) for _ in range(rng.integers(1,4))]
    h=lambda x:np.min(np.stack([(x@k.T).max(-1) for k in K],-1),-1)
    return lambda x:(h(np.asarray(x,float))-h(-np.asarray(x,float)[...,::-1]))/2
def pt(b,c,d=1.,a=0.): b,c=np.broadcast_arrays(b,c); return np.stack([np.full(b.shape,a),b,c,np.full(b.shape,d)],-1)
buruk=(0,);lo=9;sempit=9;n_ok=0
for n in range(J):
    G=acak(); g=G(pt(0*C,C))
    if g[0]<1e-6: continue   # di bawah resolusi kisi
    # semua syarat kappa: titik (b,c) dengan b+c<=1, titik sentuh c*
    c=np.concatenate([C]*4); gg=np.concatenate([g]*4)
    b=np.concatenate([0*C,np.clip(2*g-C,0,C),C,C*rng.random(len(C))]); ok=b+c<=1; b,c=b[ok],c[ok]
    F=G(pt(b,c)); kiri=-9.;kanan=9.
    N=r*F[:,None]-b[:,None]-g[None,:]; D=(c-b)[:,None]-C[None,:]
    with np.errstate(all='ignore'): Q=N/D
    kiri=np.max(np.where(D<-1e-13,Q,-9)); kanan=np.min(np.where(D>1e-13,Q,9))
    assert kiri<=kanan+1e-7,(kiri,kanan)
    sempit=min(sempit,min(kanan,1.05)-kiri); n_ok+=1
    kp=kiri+.1*(min(kanan,1.05)-kiri); dl=np.max(g-kp*C)
    x=np.sort(rng.random((400,4))**rng.choice([1,4,20],(400,1)),1); x[:250,0]=0
    x=np.r_[x,pt(b,c)]
    Fx=G(x); x=x[Fx>1e-13]; Fx=Fx[Fx>1e-13]; L=dl*x[:,3]+kp*x[:,2]+(1-dl-kp)*x[:,1]; q=L/Fx
    lo=min(lo,q.min()); 
    if q.max()>buruk[0]: buruk=(q.max(),g[0],kp)
print("kisi",M,"indeks diperiksa",n_ok,"; selang [kappa2,kappa1] tersempit",sempit)
print("wakil pada indeks acak: wakil/F minimum",lo,"maksimum",buruk[0],"(f,kappa) =",buruk[1:])
u=np.linspace(0,1,100001)
print("maks (r+1-u)u(2-u) pada [0,1] =",((r+1-u)*u*(2-u)).max(),"< 2(r-1) =",2*(r-1))
u=np.linspace(1,2,100001); print("min u^2+(r-5)u+2 =",(u*u+(r-5)*u+2).min(),"; min u^2+(r-4)u+2 =",(u*u+(r-4)*u+2).min())
