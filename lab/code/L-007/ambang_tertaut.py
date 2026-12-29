"""Uji Teorema 12: LP-PIVOT berambang tertaut (r seragam pada [0,1/3]u[2/3,1], O:d<r, I:d<1-r)."""
import itertools,random,numpy as np
from fractions import Fraction as Q
from scipy.optimize import linprog,milp,LinearConstraint,Bounds
from scipy.sparse import coo_matrix
random.seed(12);rng=np.random.default_rng(12)
def langkah(V,st,p,O,I):
  """terapkan satu pivot; kembalikan daftar keputusan baru; galat bila bertentangan"""
  new=[]
  def put(x,y,z):
    if st[x,y]==0: st[x,y]=z;new.append((x,y,z))
    else: assert st[x,y]==z,'bertentangan'
  R=[v for v in V if v!=p]
  for k in R: put(p,k,1 if k in O else -1);put(k,p,1 if k in I else -1)
  for x in R:
    for y in R:
      if x==y: continue
      if x in I and y in O: put(x,y,1)
      if (x in O and y not in O) or (y in I and x not in I): put(x,y,-1)
  return new
def transitif(n,st):
  return all(not(st[i,j]==1 and st[j,k]==1) or st[i,k]==1 for i,j,k in itertools.permutations(range(n),3))
# (1) lema keputusan: I dan O sembarang, asalkan menghormati status
c=0
for t in range(60000):
  n=random.randint(3,8);V=list(range(n));st={(i,j):0 for i in V for j in V if i!=j};a,b=random.random(),random.random()
  while V:
    p=random.choice(V);O={k for k in V if k!=p and(st[p,k]==1 or st[p,k]==0 and random.random()<a)};I={k for k in V if k!=p and(st[k,p]==1 or st[k,p]==0 and random.random()<b)}
    langkah(V,st,p,O,I);V.remove(p)
  assert transitif(n,st);c+=1
print('(1) lema keputusan, pilihan acak sembarang:',c,'jalannya, 0 pelanggaran')
# (2) ketaksamaan per pola, bilangan bulat; d=x/N, H skala 2N
N=120
x=np.arange(N+1);H=np.where(3*x<=N,3*x,np.where(3*x<=2*N,N,3*x-N)) # 2N*H
a,b,cc=np.meshgrid(x,x,x,indexing='ij');ok=cc<=a+b;A,B,C=H[a],H[b],H[cc];mx=-10**18
for ti,tj,tk in itertools.product((0,1),repeat=3):
  fj=(3*b-3*N) if tj else (N-3*b);fi=(3*a-3*N) if ti else (N-3*a);ps=(3*cc-2*N) if tk else -3*cc
  for al,be in itertools.product((1,2),repeat=2):
    F=al*np.maximum(C-A,0)*fj+be*np.maximum(C-B,0)*fi+2*np.maximum(2*N-A-B,0)*ps
    mx=max(mx,int(F[ok].max()))
print('(2) ketaksamaan pola pada kisi 1/%d: %d titik x 8 jenis x 4 bobot, nilai terbesar %d'%(N,ok.sum(),mx));assert mx<=0
# (3) algoritma penuh
def lpdata(n):
  P=[(i,j) for i in range(n) for j in range(n) if i!=j];ix={p:q for q,p in enumerate(P)};r,c,v=[],[],[];m=0
  for i,j,k in itertools.permutations(range(n),3):
    r+=[m]*3;c+=[ix[i,k],ix[i,j],ix[j,k]];v+=[1,-1,-1];m+=1
  return P,ix,coo_matrix((v,(r,c)),shape=(m,len(P))).tocsr()
def solve(n,Arc,partial=False,integer=False,noise=0):
  P,ix,M=lpdata(n);w=np.array([1. if p in Arc else -1. for p in P]);w2=w+noise*rng.normal(size=len(P));ub=np.zeros(M.shape[0]);cons=[LinearConstraint(M,-np.inf,ub)]
  if partial:
    E=np.zeros((n*(n-1)//2,len(P)))
    for q,(i,j) in enumerate(itertools.combinations(range(n),2)):E[q,ix[i,j]]=E[q,ix[j,i]]=1
    cons.append(LinearConstraint(E,1,np.inf))
  z=milp(w2,constraints=cons,bounds=Bounds(0,1),integrality=np.full(len(P),int(integer)))
  d=np.clip(z.x,0,1);d[d<1e-9]=0;d[d>1-1e-9]=1
  return {p:d[q] for p,q in ix.items()},float(sum(d[q] if p in Arc else 1-d[q] for p,q in ix.items()))
def nilaiI(d,Arc,new): 
  return sum((z==-1) if (x,y) in Arc else (z==1) for x,y,z in new),sum(d[x,y] if (x,y) in Arc else 1-d[x,y] for x,y,z in new)
def potong(d,V,p):
  s={0,1/3,2/3,1}
  for k in V:
    if k!=p: s|={d[p,k],1-d[k,p]}
  s=sorted(t for t in s if t<=1/3+1e-12 or t>=2/3-1e-12);o=[]
  for u,v in zip(s,s[1:]):
    if v-u>1e-11 and not(u>=1/3-1e-12 and v<=2/3+1e-12): o.append(((u+v)/2,(v-u)*1.5))
  return o
def himp(d,st,V,p,r):
  O={k for k in V if k!=p and(st[p,k]==1 or st[p,k]==0 and d[p,k]<r)};I={k for k in V if k!=p and(st[k,p]==1 or st[k,p]==0 and d[k,p]<1-r)};return O,I
def jalan(n,Arc,d,partial=False):
  """versi deterministik; juga memeriksa harapan satu langkah <= 3 x suku LP"""
  V=list(range(n));st={(i,j):0 for i in V for j in V if i!=j};tot=0;lk=0
  while V:
    ec=el=0;best=None
    for p in V:
      for r,m in potong(d,V,p):
        O,I=himp(d,st,V,p,r);s2=dict(st);new=langkah(V,s2,p,O,I);c,l=nilaiI(d,Arc,new);ec+=m*c;el+=m*l
        if best is None or c-3*l<best[0]-1e-12: best=(c-3*l,p,s2,c)
    assert ec<=3*el+1e-7,(ec,el)
    if el>1e-9: lk=max(lk,ec/el)
    tot+=best[3];st=best[2];V.remove(best[1])
  assert transitif(n,st)
  if partial: assert all(not(st[i,j]==1 and st[j,i]==1) for i,j in itertools.combinations(range(n),2))
  assert tot==sum((st[e]==-1) if e in Arc else (st[e]==1) for e in st)
  return tot,lk
def setengah(n,Arc,d):
  V=list(range(n));st={(i,j):0 for i in V for j in V if i!=j};tot=0
  while V:
    best=None
    for p in V:
      O={k for k in V if k!=p and(st[p,k]==1 or st[p,k]==0 and d[p,k]<.5)};I={k for k in V if k!=p and(st[k,p]==1 or st[k,p]==0 and d[k,p]<.5)}
      s2=dict(st);c,l=nilaiI(d,Arc,langkah(V,s2,p,O,I))
      if best is None or c-4*l<best[0]-1e-12: best=(c-4*l,p,s2,c)
    tot+=best[3];st=best[2];V.remove(best[1])
  return tot
for partial in(False,True):
  B=[0]*3;cnt=0;menang=[0,0,0];S=[0,0,0]
  for n,m in((4,250),(5,200),(7,80),(9,30)):
    for t in range(m):
      pr=random.choice([.2,.35,.5,.7]);Arc={(i,j) for i in range(n) for j in range(n) if i!=j and random.random()<pr}
      if t%5==0: # bipartit dua arah terganggu
        Arc={(i,j) for i in range(n) for j in range(n) if i!=j and((i<n//2)!=(j<n//2))!=(random.random()<.05)}
      d,l=solve(n,Arc,partial);_,o=solve(n,Arc,partial,True);o=round(o)
      c,lk=jalan(n,Arc,d,partial);d2,l2=solve(n,Arc,partial,noise=.7);_,lk2=jalan(n,Arc,d2,partial)
      cnt+=1;B[1]=max(B[1],lk,lk2)
      if o==0: assert c==0
      else: B[0]=max(B[0],c/o);B[2]=max(B[2],o/l)
      e=setengah(n,Arc,d);menang[0 if c<e else 1 if c==e else 2]+=1;S[0]+=c;S[1]+=e;S[2]+=o
  print('(3) parsial' if partial else '(3) prapeurutan',cnt,'digraf: biaya/OPT terbesar %.4f; harapan/suku LP satu langkah terbesar %.4f; OPT/LP terbesar %.4f'%tuple(B),'| tertaut lebih murah/sama/lebih mahal daripada ambang 1/2:',menang,'jumlah biaya (tertaut, 1/2, OPT):',S,flush=True)
# (4) contoh Proposisi 11
for m in(3,5,7):
  n=2*m;e=1e-3;Arc={(i,j) for i in range(n) for j in range(n) if(i<m)!=(j<m)}
  d={(i,j):(.5-e if (i,j) in Arc else 1-2*e) for i in range(n) for j in range(n) if i!=j}
  print('(4) bipartit m=%d: tertaut %d, ambang 1/2 %d, OPT %d'%(m,jalan(n,Arc,d)[0],setengah(n,Arc,d),m*m),flush=True)
