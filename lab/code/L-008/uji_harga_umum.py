"""Harga linearisasi terburuk untuk SEMUA indeks yang homogen, ikut bergeser, monoton, dan setangkup (S).
Untuk titik x_i, y_j dengan sum lam_i x_i = sum mu_j y_j, maksimumkan sum lam F(x_i) / sum mu F(y_j)
lewat program linear pecahan. Kendala lengkap antar titik: F(x)<=l*F(y)+t bila x<=l*y+t*1."""
import numpy as np, sys
from scipy.optimize import linprog, differential_evolution
def puncak(x,y):
    # sudut daerah {(l,t): l>=0, l*y_i+t>=x_i}
    d=len(x); S=[(0.0,max(x))]
    for i in range(d):
        for j in range(i+1,d):
            if abs(y[i]-y[j])<1e-12: continue
            l=(x[i]-x[j])/(y[i]-y[j]); t=x[i]-l*y[i]
            if l>=-1e-12 and all(l*y[k]+t>=x[k]-1e-11 for k in range(d)): S.append((max(l,0),t))
    return S
def harga(X,lam,Y,mu,setangkup=True):
    d=len(X[0]); P=[tuple(p) for p in X]+[tuple(p) for p in Y]; m=len(P)
    if setangkup: P+= [tuple(1-v for v in p[::-1]) for p in P[:m]]
    N=len(P); A=[];b=[]
    # peubah: G=s*F (N buah), s
    for i in range(N):
        for j in range(N):
            if i!=j:
                for l,t in puncak(P[i],P[j]):
                    r=np.zeros(N+1); r[i]+=1; r[j]-=l; r[N]-=t; A.append(r)
        r=np.zeros(N+1); r[i]=1; r[N]=-1; A.append(r)
    Ae=[];be=[]
    if setangkup:
        for i in range(m):
            r=np.zeros(N+1); r[i]=1;r[i+m]=1;r[N]=-1; Ae.append(r);be.append(0)
    r=np.zeros(N+1); r[len(X):len(X)+len(Y)]=mu; Ae.append(r);be.append(1)
    c=np.zeros(N+1); c[:len(X)]=-np.array(lam)
    R=linprog(c,A_ub=np.array(A),b_ub=np.zeros(len(A)),A_eq=np.array(Ae),b_eq=be,bounds=[(0,None)]*(N+1),method="highs")
    return (-R.fun,R.x) if R.status==0 else (0,None)
if __name__=="__main__":
    import random
    def P3(a,b,c,f): return sorted((b,(1-f)*a+f*c,f*a+(1-f)*c))[1]
    print("Segitiga, F = median{b,(1-f)a+fc,fa+(1-f)c}: batas bawah 2(1-f)")
    for f in(.1,.01,.001): print("  f",f,((1-f)*P3(0,0,1,f)+f*P3(0,1,1,f))/P3(0,f,1,f), "LP semua indeks:",harga([(0,0,1),(0,1,1)],[1-f,f],[(0,f,1)],[1])[0])
    print("Lima parameter, F=(H+H*)/2")
    H=lambda x,f,g:min((1-f)*x[3]+f*x[4],(1-g)*x[2]+g*x[4])
    F=lambda x,f,g:(H(x,f,g)+1-H([1-v for v in x[::-1]],f,g))/2
    for g in(.1,.01,.001):
        f=g*g; print("  g",g,"rasio",F((0,0,0,g,1),f,g)/((1-g)*F((0,0,0,0,1),f,g)+g*F((0,0,0,1,1),f,g)),">= 1/(2g) =",1/(2*g))
    # batas atas pada indeks acak: H acak = min-max bentuk linear berbobot peluang, lalu dirata-ratakan dengan bayangannya
    random.seed(7)
    def acak(d):
        W=[]
        for _ in range(random.randint(1,4)):
            K=[]
            for _ in range(random.randint(1,4)):
                w=[random.random()**random.choice([1,6]) for _ in range(d)]; s=sum(w); K.append([v/s for v in w])
            W.append(K)
        h=lambda x:min(max(sum(p*q for p,q in zip(w,x)) for w in K) for K in W)
        return lambda x:(h(x)-h([-v for v in x[::-1]]))/2
    for d in(3,4):
        lo=9;hi=0
        for _ in range(3000):
            G=acak(d); f=G([0]*(d-1)+[1])
            for _ in range(40):
                x=sorted(random.random()**random.choice([1,4,12]) for _ in range(d))
                if random.random()<.6:x[0]=0
                L=(x[0]+(1-f)*x[1]+f*x[2]) if d==3 else (1-f)*x[2]+f*x[3]
                r=L/G(x); lo=min(lo,r);hi=max(hi,r)
        print("d",d,"wakil/F pada 3000 indeks acak: ",lo,hi)
    # pencarian harga terburuk: 3 titik X dan 3 titik Y dengan pusat massa sama
    sc=lambda u:10**(-3.5*(1-u)) if u<1 else 1.0
    def tujuan(v,d):
        k=d-1;q=d-2;i=0;X=[];Y=[]
        for S in(X,Y):
            for _ in range(k):
                z=sorted(v[i:i+q]);i+=q
                S.append([0]+[0 if u<.12 else 1 if u>.88 else sc((u-.12)/.76) for u in z]+[1])
        # bobot: LP kelayakan diganti pecahan bebas; pilih bobot layak lewat kombinasi acak bertujuan
        A=np.vstack([np.hstack([np.array(X).T,-np.array(Y).T]),np.r_[np.ones(k),np.zeros(k)]])
        R=linprog(v[i:i+2*k]-.5,A_eq=A,b_eq=[0]*d+[1],bounds=[(0,1)]*(2*k),method="highs")
        if R.status: return 0
        w=R.x
        try:return -harga(X,w[:k],Y,w[k:])[0]
        except Exception:return 0
    for d in(3,4):
      for seed in(1,2):
        n=2*(d-1)*(d-1)
        R=differential_evolution(tujuan,[(0,1)]*n,args=(d,),seed=seed,maxiter=60,popsize=6,polish=False)
        print("LP d",d,"benih",seed,"harga terbesar",-R.fun,"; batas terbukti",{3:2,4:3}[d],flush=True)
