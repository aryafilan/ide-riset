"""Faktor terbaik pada trapesium bila hanya f=F(0,0,0,1) yang diketahui.
R(x,y)=sup F(x)/F(y) atas semua indeks wajar setangkup dengan f tertentu dihitung tepat lewat selubung:
F(y) diambil terkecil, lalu F(x) terbesar yang cocok dengan F(e4)=f, F(e3)=1-f, F(y), dan bayangan y.
rho(f)=min_L max_{x,y} R(x,y) L(y)/L(x), L=beta b+gamma c+f d (skala bebas), a=0 dan d=1."""
import numpy as np, sys
from scipy.optimize import minimize
def bawah(b,c,f): return np.maximum(np.maximum(f,(1-f)*b),np.minimum(1,b+c)/2)
def dominasi(X,Z,v):
    # min t+lam*v dengan t+lam*Z>=X, lam>=0 (t boleh negatif: F ikut bergeser); LP dua peubah
    # X: (m,4), Z:(k,4), v:(k,)
    h=np.full((len(X),len(Z)),np.inf); D=X[:,None,:]; E=Z[None,:,:]
    # fungsi lam -> max_i(X_i-lam Z_i)+lam v konveks; titik patah pada perpotongan
    kand=[np.zeros(h.shape)]
    for i in range(4):
        for j in range(i):
            with np.errstate(all='ignore'): l=(D[...,i]-D[...,j])/(E[...,i]-E[...,j])
            kand.append(np.where(np.isfinite(l)&(l>0),l,0))
    for l in kand: h=np.minimum(h,(D-l[...,None]*E).max(-1)+l*v[None,:])
    return h
def tabel(f,X,Y):
    P=lambda V:np.stack([0*V[:,0],V[:,0],V[:,1],1+0*V[:,0]],-1)
    x=P(X);y=P(Y);phi=bawah(Y[:,0],Y[:,1],f); yb=1-y[:,::-1]
    U=np.minimum(dominasi(x,np.array([[0,0,0,1.],[0,1,1,1.]]),np.array([f,1-f])).min(1),np.maximum(1,X.sum(1))/2)[:,None]
    U=np.minimum(U,np.minimum(dominasi(x,y,phi),dominasi(x,yb,1-phi)))
    return U/phi[None,:]
def titik(f,n,rng):
    s=np.unique(np.r_[0,np.geomspace(min(f,.1)/20,1,n),np.arange(1,5)*f/2,f/(1-f),2*f-f/(1-f),(.5-f)/(1-f),.5/(1-f),.5,1-f]); s=s[(s>=0)&(s<=1)]
    b,c=np.meshgrid(s,s); k=b<=c; V=np.stack([b[k],c[k]],-1)
    W=np.stack([np.clip(2*f-s,0,s),s],-1)
    return np.unique(np.r_[V,W],axis=0)
def rho(f,n=22):
    X=titik(f,n,None); T=tabel(f,X,X)
    def nilai(p):
        L=p[0]*X[:,0]+p[1]*X[:,1]+f
        if L.min()<=0: return 99.
        return (T*L[None,:]/L[:,None]).max()
    best=None
    for q in(.2,.4,.6,.8,1.):
        o=minimize(nilai,[1-f-q,q],method='Nelder-Mead',options=dict(xatol=1e-7,fatol=1e-9,maxiter=600))
        if best is None or o.fun<best.fun: best=o
    L=best.x[0]*X[:,0]+best.x[1]*X[:,1]+f; A=T*L[None,:]/L[:,None]
    I=np.argwhere(A>best.fun-1e-4)
    return best.fun,best.x,[(X[i].round(5).tolist(),X[j].round(5).tolist()) for i,j in I[:6]],len(I)
if __name__=="__main__":
    print("(1+sqrt17)/2 =",(1+17**.5)/2)
    for f in(1e-5,1e-3,.01,.05,.1,.15,.2,.25,.3,.35,.4,.45,.49):
        r,p,I,k=rho(f); print(f"f={f}: rho={r:.5f} (3-2f={3-2*f:.3f}) beta={p[0]:.4f} gamma={p[1]:.4f} jumlah={p.sum()+f:.4f} ketat({k})",I[:4],flush=True)
