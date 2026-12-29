"""Pakai: python3 ambang_kontinu.py kont.so B nilai | cari [tertaut]"""
import sys,ctypes,numpy as np,time
from scipy.optimize import linprog
L=ctypes.CDLL(sys.argv[1]);B=int(sys.argv[2]);mode=sys.argv[3];M=B+B*B
print('keadaan',L.mulai(B))
P=lambda a:a.ctypes.data_as(ctypes.c_void_p)
def lawan(mu,rho,n=20000,seed=1,mk=80):
  D=np.zeros((mk,6));Sx=np.zeros((mk,6),np.int32);T=np.zeros(mk,np.int32);v=np.zeros(mk)
  c=L.lawan(P(mu),ctypes.c_double(rho),n,seed,mk,P(D),P(Sx),P(T),P(v));return c,D,Sx,T,v
def vek(d,s,t):
  a=np.zeros(M);b=np.zeros(M);d=d.copy();s=s.copy();L.vektor(P(d),P(s),int(t),P(a),P(b));return a,b
def F(k,x): return min(1,max(0,x*B-k))
def insiden(d,non): # Pr(d<rO)+Pr(d<rI)
  a=np.zeros(M)
  for r in range(M):
    if r<B: q=(1-F(r,d))+F(r,1-d) if False else (1-F(r,d))+(F(r,1-d))
    else: q=(1-F((r-B)//B,d))+(1-F((r-B)%B,d))
    a[r]=q if non else 2-q
  return a,np.full(M,2*((1-d) if non else d))
def rasio(mu,n=40000,seeds=3):
  lo=1.
  for d in np.linspace(0,1,1001):
    for non in(0,1):
      a,b=insiden(d,non);A,Bb=a@mu,b@mu
      if A>1e-9: lo=max(lo,A/Bb if Bb>1e-12 else 99)
  hi=max(6.,lo+.01);w=None
  while hi-lo>1e-3:
    m=(lo+hi)/2;ok=True
    for s in range(seeds):
      c,D,Sx,T,v=lawan(mu,m,n,s+1)
      if c: ok=False;w=(D[0].round(4),Sx[0],bin(T[0]),v[0]);break
    if ok: hi=m
    else: lo=m
  return hi,w
if __name__=='__main__' and mode=='nilai':
  for w in range(1,B//2+1):
    mu=np.zeros(M);mu[:w]=1;mu[B-w:B]+=1;mu/=mu.sum();print('tertaut, r di [0,w]u[1-w,1], w=%.3f'%(w/B),*rasio(mu),flush=True)
if __name__=='__main__' and mode=='cari':
  tert=len(sys.argv)>4;pool=[]
  for d in np.linspace(0,1,41):
    for non in(0,1): pool.append(insiden(d,non))
  def feas(rho):
    for it in range(150):
      A=np.array([a-rho*b for a,b in pool]);A=np.hstack([A,-np.ones((len(A),1))])
      ub=[(0,None if(r<B or not tert) else 0) for r in range(M)]+[(-1,None)]
      r=linprog(np.r_[np.zeros(M),1],A_ub=A,b_ub=np.zeros(len(A)),A_eq=[np.r_[np.ones(M),0]],b_eq=[1],bounds=ub,method='highs')
      if r.x[-1]>1e-5: return None
      mu=np.maximum(r.x[:M],0);c,D,Sx,T,v=lawan(mu,rho,8000,it+1,60)
      if c==0 or v[0]<2e-5:
        c,D,Sx,T,v=lawan(mu,rho,60000,it+999,60)
        if c==0 or v[0]<2e-5: return mu
      for q in range(c): pool.append(vek(D[q],Sx[q],T[q]))
    print('iterasi habis',rho);return None
  lo,hi,best=1.5,3.2,None
  while hi-lo>.01:
    m=(lo+hi)/2;t=time.time();r=feas(m);print(round(m,4),r is not None,len(pool),round(time.time()-t,1),flush=True)
    if r is None: lo=m
    else: hi=m;best=r
  if best is not None:
    for r in np.argsort(-best)[:30]:
      if best[r]>1e-3: print('tertaut %d'%r if r<B else ('bebas',(r-B)//B,(r-B)%B),round(best[r],4))
