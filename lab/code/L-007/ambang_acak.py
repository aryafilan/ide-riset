"""Aturan ambang acak terbaik untuk LP-PIVOT (penyuntingan/penghapusan) pada kisi d=0..K.
Aturan: (rO+,rO-,rI+,rI-); pasangan belum diputus masuk bila d<r. Campuran aturan dipilih lewat LP + bidang potong.
Pakai: python3 ambang_acak.py oracle.so K hapus|sunting [ikat]"""
import sys,ctypes,itertools,numpy as np
from scipy.optimize import linprog
so,K,ver=sys.argv[1],int(sys.argv[2]),sys.argv[3]; ikat=len(sys.argv)>4
L=ctypes.CDLL(so);S=2*(K+1)+2
n=L.siapkan(K,int(ver=='hapus'));print('konfigurasi',n,flush=True)
if ikat: rules=[(a,a,b,b) for a in range(K+2) for b in range(K+2)]
else: rules=list(itertools.product(range(K+2),repeat=4))
if ver=='hapus': rules=[(a,0,b,0) for a in range(K+2) for b in range(K+2)]
R=np.array(rules);M=len(R)
IN=np.zeros((2,S,M),bool) # sisi O / I
for s in range(S):
  for side in (0,1):
    if s==0: IN[side,s]=True
    elif s==1: pass
    elif s<3+K: IN[side,s]=(s-2)<R[:,2*side]
    else: IN[side,s]=(s-3-K)<R[:,2*side+1]
big=1e3
cost=np.zeros((S,2));lp=np.zeros(S)
for d in range(K+1):
  cost[2+d]=(0,1);lp[2+d]=d/K
  cost[3+K+d]=(big if ver=='hapus' else 1,0);lp[3+K+d]=1-d/K
idx={(0,1):0,(0,2):1,(1,0):2,(1,2):3,(2,0):4,(2,1):5}
def rows(c):
  A=np.zeros(M);B=np.zeros(M)
  for p,(j,k) in enumerate([(1,2),(0,2),(0,1)]):
    Oj,Ok=IN[0,c[idx[p,j]]],IN[0,c[idx[p,k]]];Ij,Ik=IN[1,c[idx[j,p]]],IN[1,c[idx[k,p]]]
    for (x,Ox,Ix,Oy,Iy) in ((c[idx[j,k]],Oj,Ij,Ok,Ik),(c[idx[k,j]],Ok,Ik,Oj,Ij)):
      if x<2: continue
      pl=Ix&Oy; mi=((Ox&~Oy)|(Iy&~Ix))&~pl
      A+=pl*cost[x,0]+mi*cost[x,1];B+=(pl|mi)*lp[x]
  return A,B
def table(mu):
  sup=np.nonzero(mu>1e-12)[0];T=np.zeros((S,S,S,S,4),np.float32)
  for r in sup:
    o=IN[0,:,r];i=IN[1,:,r];w=mu[r]
    Oj=o[:,None,None,None];Ok=o[None,:,None,None];Ij=i[None,None,:,None];Ik=i[None,None,None,:]
    p=Ij&Ok;T[...,0]+=w*p;T[...,1]+=w*(((Oj&~Ok)|(Ik&~Ij))&~p)
    p=Ik&Oj;T[...,2]+=w*p;T[...,3]+=w*(((Ok&~Oj)|(Ij&~Ik))&~p)
  return T
PA,PB=[],[]
for s in range(2,S): # pasangan yang memuat pivot
  a=np.zeros(M)
  for side in(0,1): a+=np.where(IN[side,s],cost[s,0],cost[s,1])
  PA.append(a);PB.append(np.full(M,2*lp[s]))
seen=set()
def feas(rho,mx=400):
  for it in range(mx):
    A=np.array(PA)-rho*np.array(PB)
    A=np.hstack([A,-np.ones((len(A),1))])
    r=linprog(np.r_[np.zeros(M),1],A_ub=A,b_ub=np.zeros(len(A)),A_eq=[np.r_[np.ones(M),0]],b_eq=[1],bounds=[(0,None)]*M+[(-1,None)],method='highs')
    if r.x[-1]>1e-6: return None
    mu=np.maximum(r.x[:M],0)
    nil=(cost-rho*lp[:,None]).astype(np.float32);nil[:2]=0
    T=table(mu);h=np.zeros((60,6),np.int32);pe=np.zeros(60,np.float32)
    m=L.cari(T.ctypes.data_as(ctypes.c_void_p),nil.ravel().ctypes.data_as(ctypes.c_void_p),60,h.ctypes.data_as(ctypes.c_void_p),pe.ctypes.data_as(ctypes.c_void_p))
    new=0
    for q in range(m):
      t=tuple(h[q])
      if t in seen or pe[q]<2e-6: continue
      seen.add(t);a,b=rows(t);PA.append(a);PB.append(b);new+=1
    if not new: return mu
  print('habis iterasi');return None
lo,hi,best=1.0,4.2 if ver=='sunting' else 2.2,None
while hi-lo>2e-3:
  mid=(lo+hi)/2;m=feas(mid)
  if m is None: lo=mid
  else: hi=mid;best=m
print(f'{ver} K={K} ikat={ikat} rasio per tripel terbaik ~ {hi:.4f}; kendala {len(PA)}')
if best is not None:
  for r in np.argsort(-best)[:25]:
    if best[r]>1e-4: print('  ',rules[r],round(best[r],4))
