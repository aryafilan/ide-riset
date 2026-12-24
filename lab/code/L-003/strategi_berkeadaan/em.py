"""L-003, sesi 2026-12-25 02.32 WIB, uji eksploratif Q.1a (heuristik, bukan bukti). Strategi berkeadaan beberapa rata-rata bergerak (EMA) isi himpunan dalam waktu log.
Pakai: q waktu K rate:G:B [rate:G:B ...]; p = interpolasi multilinear pada simpul B^d, antisimetris."""
import sys,time,ctypes,itertools,numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix,coo_matrix
q=float(sys.argv[1]);tl=float(sys.argv[2]);K=int(sys.argv[3]);D=[tuple(float(z) for z in a.split(':')) for a in sys.argv[4:]]
rate=[d[0] for d in D];G=[int(d[1]) for d in D];Bn=[int(d[2]) for d in D];dd=len(D)
tag='_'.join(sys.argv[1:2]+sys.argv[4:]).replace(':','-')
L=ctypes.CDLL('./da.so');L.solve.restype=ctypes.c_double
r=1/q;J=int(np.log(1e6)/np.log(q));W=r**np.arange(J);tail=r**J/(1-r)
def upd(m,g,a,e):
    z=m+(1-q**-a)*(e*(g-1)-m);R=int(np.floor(z+.5)) if e else g-1-int(np.floor((g-1-z)+.5))
    if e and R<=m<g-1:R=m+1
    if not e and R>=m>0:R=m-1
    return R
# keadaan terjangkau dari 0 dan 1
st={};ls=[];q_=[tuple([0]*dd),tuple(g-1 for g in G)]
for z in q_: st[z]=len(ls);ls.append(z)
i=0;nx=[]
while i<len(ls):
    z=ls[i];row=[]
    for e in (0,1):
        t=tuple(upd(m,g,a,e) for m,g,a in zip(z,G,rate))
        if t not in st: st[t]=len(ls);ls.append(t)
        row.append(st[t])
    nx.append(row);i+=1
nx=np.array(nx);n0=len(ls);kp=np.array([st[tuple(g-1-m for m,g in zip(z,G))] for z in ls])
assert (nx[kp][:,::-1]==kp[nx]).all()
# keadaan (posisi, bit terakhir)
N=2*n0;src=np.r_[np.arange(N),np.arange(N)];pos=np.arange(N)//2
dst=np.r_[2*nx[pos,0],2*nx[pos,1]+1]
o_=np.argsort(dst,kind='stable');pr=src[o_].astype(np.int32);ps=np.r_[0,np.cumsum(np.bincount(dst,minlength=N))].astype(np.int32)
bb=(np.arange(N)%2).astype(np.int32)
# interpolasi
P0=np.array(ls,float)/(np.array(G)-1)
sh=tuple(Bn);nn=int(np.prod(Bn));RR=[];CC=[];VV=[];cst=np.zeros(n0)
fl=[np.minimum((P0[:,j]*(Bn[j]-1)).astype(int),Bn[j]-2) for j in range(dd)];fr=[P0[:,j]*(Bn[j]-1)-fl[j] for j in range(dd)]
for co in itertools.product((0,1),repeat=dd):
    w=np.ones(n0);ix=0
    for j in range(dd): w=w*(fr[j] if co[j] else 1-fr[j]);ix=ix*Bn[j]+fl[j]+co[j]
    mi=nn-1-ix;a=ix<mi;b=ix>mi
    RR+=[np.nonzero(a)[0],np.nonzero(b)[0]];CC+=[ix[a],mi[b]];VV+=[w[a],-w[b]];cst[b]+=w[b];cst[ix==mi]+=.5*w[ix==mi]
H=nn//2;M=coo_matrix((np.concatenate(VV),(np.concatenate(RR),np.concatenate(CC))),shape=(n0,H)).tocsr()
C=H;ip=ctypes.POINTER(ctypes.c_int);dp=ctypes.POINTER(ctypes.c_double);fp=ctypes.POINTER(ctypes.c_float)
I=lambda a:a.ctypes.data_as(ip);full=lambda h:np.repeat(np.clip(M@h+cst,0,1),2)
def solve(F,pe,warm=1,tol=3e-5):
    pi=np.ceil(pe*K-1e-7).astype(np.int32)
    m=L.solve(N,I(ps),I(pr),I(bb),ctypes.c_double(r),ctypes.c_double(F),I(pi),K,5000,ctypes.c_double(tol),warm)
    o=np.zeros(N,np.float32);L.val0(N,K,o.ctypes.data_as(fp));return m,o,pi
def cut(pe,pi,s):
    a=np.zeros(J,np.int32);b=np.zeros(J,np.int32)
    L.path(I(ps),I(pr),I(bb),I(pi),pe.ctypes.data_as(dp),K,int(s),J,I(a),I(b))
    w=W.copy();w[-1]+=tail;return a,w,float(w@b)
rows=[];rhs=[]
def add(a,w,ma):
    u=np.bincount(a//2,weights=w,minlength=n0);c=np.r_[M.T@u,-ma]
    rows.append(c/ma);rhs.append(-(u@cst)/ma)
x=None
lo=np.zeros(C+1);hi=np.ones(C+1);hi[0]=0;hi[C]=5
nd=np.array(list(itertools.product(*[np.linspace(0,1,b) for b in Bn])))[:H]
x=np.clip((nd.mean(1)-.5)*2+.5,0,1);x[0]=0
def evalp(h,F0,NC=40):
    pe=full(h);F=F0
    for _ in range(15):
        m,o,pi=solve(F,pe);idx=np.argsort(-o)[:NC*10];idx=idx[o[idx]>3e-3]
        if len(idx)==0:break
        idx=np.unique(np.r_[idx[:NC//2],np.random.choice(idx,min(len(idx),NC//2),replace=False)]);g=F
        for s in idx:
            a,w,ma=cut(pe,pi,s)
            if ma>0: add(a,w,ma);g=max(g,float(pe[a]@w)/ma)
        F=g if g>F+1e-5 else F+1e-3
    return F
if __name__=='__main__':
    t0=time.time();UB=9;LB=0;it=0;best=x.copy();print('keadaan',N,'simpul',C,flush=True)
    while time.time()-t0<tl:
        F=evalp(x,max(LB,1.4) if it else 1.6)
        if F<UB:UB=F;best=x.copy();np.save('e_'+tag+'.npy',best)
        A=np.array(rows);s=linprog(np.r_[np.zeros(C),1],A_ub=csr_matrix(A),b_ub=rhs,bounds=np.c_[lo,hi],method='highs-ds')
        LB=max(LB,s.fun);it+=1;sl=np.array(rhs)-A@s.x
        if len(rows)>6*C+4000:
            kq=np.argsort(sl)[:4*C+2500];rows=[rows[i] for i in kq];rhs=[rhs[i] for i in kq]
        x=.4*s.x[:C]+.6*best if it%4 else s.x[:C]
        if it%20==0:print(it,len(rows),'LB',round(LB,4),'UB',round(UB,4),'q*UB',round(q*UB,4),round(time.time()-t0),flush=True)
        if UB-LB<2e-3:break
    print('AKHIR',sys.argv[1:],'N',N,'C',C,'LB',round(LB,4),'UB',round(UB,4),'q*UB',round(q*UB,4),'it',it,round(time.time()-t0))
