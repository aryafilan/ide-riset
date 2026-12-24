# L-003, sesi 2026-12-25 02.32 WIB: uji eksploratif Q.1a. Lihat catatan L-003, bagian "Strategi berkeadaan".
import sys,time,ctypes,numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix
n=int(sys.argv[1]);q=float(sys.argv[2]);tl=float(sys.argv[3]);K=int(sys.argv[4]);rb=int(sys.argv[5]);bins=int(sys.argv[6]);b2=int(sys.argv[7]) if len(sys.argv)>7 else 1
L=ctypes.CDLL('./dq.so');L.solve.restype=ctypes.c_double
N=1<<n;r=1/q;J=int(np.log(1e6)/np.log(q))+n;W=r**np.arange(J);tail=r**J/(1-r)
S=np.arange(N);bit=[(S>>(n-1-j))&1 for j in range(n)]   # bit[0]=taraf terluar (terbaru)
rec=S>>(n-rb)
def kuant(js,B):
    w=W[list(js)];m=sum(w[i]*(2*bit[j]-1) for i,j in enumerate(js))/w.sum()
    return np.rint(m*B).astype(int)          # -B..B, ganjil terhadap komplemen
f1=kuant(range(rb,n),bins) if rb<n else np.zeros(N,int)
mid=rb+(n-rb)//3
f2=kuant(range(rb,mid),b2) if b2>1 and mid>rb else np.zeros(N,int)
key=lambda a,b,c:(a*(2*bins+1)+(b+bins))*(2*b2+1)+(c+b2)
k1=key(rec,f1,f2);k2=key((1<<rb)-1-rec,-f1,-f2)
can=np.minimum(k1,k2);sg=np.where(k1<k2,1,np.where(k1>k2,-1,0))
un,vid=np.unique(can,return_inverse=True);C=len(un)
ip=ctypes.POINTER(ctypes.c_int);dp=ctypes.POINTER(ctypes.c_double);fp=ctypes.POINTER(ctypes.c_float)
def full(h): return np.where(sg==1,h[vid],np.where(sg==-1,1-h[vid],.5))
def solve(F,pe):
    pi=np.ceil(pe*K-1e-7).astype(np.int32)
    m=L.solve(n,ctypes.c_double(r),ctypes.c_double(F),pi.ctypes.data_as(ip),K,3000,ctypes.c_double(3e-5),1)
    o=np.zeros(N,np.float32);L.val0(N,K,o.ctypes.data_as(fp));return m,o,pi
def cut(pe,pi,s):
    a=np.zeros(J,np.int32);b=np.zeros(J,np.int32)
    L.path(n,pi.ctypes.data_as(ip),pe.ctypes.data_as(dp),K,int(s),J,a.ctypes.data_as(ip),b.ctypes.data_as(ip))
    w=W.copy();w[-1]+=tail;return a,w,float(W@b)
rows=[];rhs=[]
def add(a,w,ma):
    c=np.zeros(C+1);np.add.at(c,vid[a],w*sg[a]);c[C]=-ma
    rows.append(c/ma);rhs.append(-(w[sg[a]==-1].sum()+.5*w[sg[a]==0].sum())/ma)
wt=sum(W[j]*bit[j] for j in range(n))/W[:n].sum()
pp=np.clip((wt-.5)*3+.5,0,1);x=np.zeros(C);cnt=np.bincount(vid,minlength=C)
x=np.bincount(vid,weights=np.where(sg==1,pp,np.where(sg==-1,1-pp,.5)),minlength=C)/cnt
zero=vid[0];lo=np.zeros(C+1);hi=np.ones(C+1);hi[zero]=0 if sg[0]==1 else 1;hi[C]=5
x=np.minimum(x,hi[:C])
def evalp(h,F0,NC=60):
    pe=full(h);F=F0
    for _ in range(15):
        m,o,pi=solve(F,pe);idx=np.argsort(-o)[:NC*8];idx=idx[o[idx]>2e-3]
        if len(idx)==0:break
        idx=np.unique(np.r_[idx[:NC//2],np.random.choice(idx,min(len(idx),NC//2),replace=False)]);g=F
        for s in idx:
            a,w,ma=cut(pe,pi,s)
            if ma>0: add(a,w,ma);g=max(g,float(pe[a]@w)/ma)
        F=g if g>F+1e-5 else F+1e-3
    return F
if __name__=='__main__':
    t0=time.time();UB=9;LB=0;it=0;best=x.copy();print('kelas',C,flush=True)
    while time.time()-t0<tl:
        F=evalp(x,max(LB,1.4) if it else 1.6)
        if F<UB:UB=F;best=x.copy();np.save('c_'+'_'.join(sys.argv[1:3]+sys.argv[4:])+'.npy',best)
        A=np.array(rows);s=linprog(np.r_[np.zeros(C),1],A_ub=csr_matrix(A),b_ub=rhs,bounds=np.c_[lo,hi],method='highs-ds')
        LB=max(LB,s.fun);it+=1
        sl=np.array(rhs)-A@s.x
        if len(rows)>6*C+4000:
            kp=np.argsort(sl)[:4*C+2500];rows=[rows[i] for i in kp];rhs=[rhs[i] for i in kp]
        x=.4*s.x[:C]+.6*best if it%4 else s.x[:C]
        if it%20==0:print(it,len(rows),'LB',round(LB,4),'UB',round(UB,4),'q*UB',round(q*UB,4),round(time.time()-t0),flush=True)
        if UB-LB<2e-3:break
    print('AKHIR',sys.argv[1:],'C',C,'LB',round(LB,4),'UB',round(UB,4),'q*UB',round(q*UB,4),'it',it,round(time.time()-t0))
