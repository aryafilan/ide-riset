"""Uji Teorema 9: program linear atas kisi + pembulatan acak yang dihilangkan keacakannya.
Pakai: python3 pembulatan_acak.py"""
import numpy as np
from scipy.optimize import linprog
from scipy.special import logsumexp

def uji(m,n,rho,rng,K=21,TH=21,w=None):
    x=rng.random((m,n)); t=(x.max(0)-x)/(x.max(0)-x.min(0))
    w=np.ones(n) if w is None else w; w2=w*w; W=w2.sum(); s0=1/(1+rho); D=1-s0
    s=np.linspace(s0,1,K); p=np.argsort(np.sqrt(((1-t)**2@w2))/(np.sqrt(((1-t)**2@w2))+np.sqrt((t**2@w2))))[-2]
    tanda=np.where(np.arange(m)==p,-1.,1.)
    best=(-9,)
    for th in np.linspace(0,1,TH):
        a=t[:,:,None]*s; f=((1-th)*(1-a)**2-th*a**2)*w2[None,:,None]*tanda[:,None,None]
        A=np.hstack([f.reshape(m,-1),np.full((m,1),W)])
        Aeq=np.zeros((n,n*K+1))
        for j in range(n): Aeq[j,j*K:(j+1)*K]=1
        r=linprog(np.r_[np.zeros(n*K),-1],A_ub=A,b_ub=np.zeros(m),A_eq=Aeq,b_eq=np.ones(n),bounds=[(0,None)]*(n*K)+[(None,None)],method='highs-ds')
        if -r.fun>best[0]: best=(-r.fun,r.x[:-1].reshape(n,K),f)
    g,X,f=best; X=np.clip(X,0,None); X/=X.sum(1,keepdims=True)
    fr=[j for j in range(n) if X[j].max()<1-1e-9]
    S=sum(sorted(w2**2)[::-1][:min(n,m-1)]); batas=D*np.sqrt(2*S*np.log(m))/W
    # harapan bersyarat dengan penaksir Hoeffding; rentang tiap suku <= 2 D w_j^2
    ES=(f*X).sum(2); lam=max(np.sqrt(2*S*np.log(m))*D,1e-12); h=4*lam/(4*D*D*S)
    kum=ES.sum(1).copy(); var=sum((2*D*w2[j])**2 for j in fr)
    pilih=[]
    for j in range(n):
        if j not in fr: k=X[j].argmax(); kum+=f[:,j,k]-ES[:,j]; continue
        var-=(2*D*w2[j])**2
        k=min((k for k in range(K) if X[j,k]>1e-12),key=lambda k:logsumexp(h*(kum+f[:,j,k]-ES[:,j]))+h*h*var/8)
        kum+=f[:,j,k]-ES[:,j]
    g2=-kum.max()/W
    return g,g2,len(fr),min(n,m-1),batas
if __name__=='__main__':
    rng=np.random.default_rng(7)
    print('  m   n  rho | sela LP  sesudah  rugi maks  batas maks  pecahan maks (batas) | menang/g>0  langgar')
    for m,n in ((5,10),(5,40),(20,10),(20,40),(60,20),(60,80)):
        for rho in (.25,1):
            R=[uji(m,n,rho,rng) for _ in range(12)]; a=np.array(R)
            print(f"{m:3d} {n:3d} {rho:4} | {np.median(a[:,0]):.4f}  {np.median(a[:,1]):.4f}  {(a[:,0]-a[:,1]).max():.4f}  {a[:,4].max():.4f}  {int(a[:,2].max())} ({int(a[0,3])}) | {(a[:,1]>0).sum()}/{(a[:,0]>1e-9).sum()}  {((a[:,0]-a[:,1])>a[:,4]+1e-9).sum()}",flush=True)
