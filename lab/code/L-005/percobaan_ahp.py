"""L-005, sesi 2026-12-26 23.32 WIB: percobaan pada matriks AHP buatan berskala Saaty (rencana langkah 4, bagian pertama).
Matriks: bobot benar w acak, penilaian = nilai skala Saaty {1/9,...,1,...,9} terdekat dengan exp(w_j-w_i) (dipotong pada 9),
lalu dengan peluang p satu penilaian diganti galat: kebalikan (arah tertukar) atau nilai Saaty acak.
Skala log: a_ij = ln(s_ij)/ln(rho), toleransi 1 berarti faktor rho (rho=1.5 secara baku).
Pembanding (semua dinilai pada toleransi 1+delta, OPT pada toleransi 1):
  poroslp : algoritma Teorema 2 / Proposisi 5 (semua poros)
  l1      : program linear jumlah kelebihan pada semua pasangan, tanpa jendela dan tanpa pembuangan
  ls      : kuadrat terkecil log (rata-rata geometrik baris, baku pada AHP)
  lsiter  : kuadrat terkecil berulang, buang pasangan bersisa terbesar sampai semua sisa <= 1+delta
  milp    : optimum eksak pada toleransi 1+delta (hanya n kecil)
Juga dicatat ketepatan menemukan penilaian yang sengaja dirusak (presisi dan perolehan himpunan pasangan yang dilanggar).
"""
import sys, math, random, time
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import lil_matrix, csr_matrix
sys.path.insert(0, __file__.rsplit('/',1)[0])
from revisi_paling_sedikit import eksak, lp_poros, langgar
from reduksi_selimut_titik import eksak_tol
SAATY=[1/9,1/8,1/7,1/6,1/5,1/4,1/3,1/2,1,2,3,4,5,6,7,8,9]
LS=np.log(SAATY)

def bangkit(n,p,rng,rho=1.5):
    w=[rng.uniform(-math.log(9)/2,math.log(9)/2) for _ in range(n)]
    a=[[0.]*n for _ in range(n)]; rusak=set()
    for i in range(n):
        for j in range(i+1,n):
            s=SAATY[int(np.argmin(abs(LS-(w[j]-w[i]))))]
            if rng.random()<p:
                s2=1/s if (rng.random()<.5 and s!=1) else rng.choice(SAATY)
                if abs(math.log(s2)-math.log(s))>math.log(rho)*2: rusak.add((i,j)); s=s2
            a[i][j]=math.log(s)/math.log(rho); a[j][i]=-a[i][j]
    return a,rusak

def pelanggar(a,w,t):
    n=len(w); return {(i,j) for i in range(n) for j in range(i+1,n) if abs(a[i][j]-(w[j]-w[i]))>t+1e-6}

def l1(a):
    n=len(a); P=[(i,j) for i in range(n) for j in range(i+1,n)]
    A=lil_matrix((2*len(P),n+len(P))); b=[]
    for r,(i,j) in enumerate(P):
        for s,z in ((2*r,1),(2*r+1,-1)):
            A[s,j]=z; A[s,i]=-z; A[s,n+r]=-1; b.append(1+z*a[i][j])
    bd=[(0,0)]+[(None,None)]*(n-1)+[(0,None)]*len(P)
    s=linprog(np.r_[[0]*n,[1]*len(P)],A_ub=csr_matrix(A),b_ub=b,bounds=bd,method='highs'); return s.x[:n]

def ls(a,aktif=None):
    n=len(a); P=aktif if aktif is not None else [(i,j) for i in range(n) for j in range(i+1,n)]
    M=np.zeros((len(P)+1,n)); y=np.zeros(len(P)+1)
    for r,(i,j) in enumerate(P): M[r,j]=1; M[r,i]=-1; y[r]=a[i][j]
    M[-1,0]=1
    return np.linalg.lstsq(M,y,rcond=None)[0]

def lsiter(a,t):
    n=len(a); P=[(i,j) for i in range(n) for j in range(i+1,n)]
    while True:
        w=ls(a,P); res=[abs(a[i][j]-(w[j]-w[i])) for i,j in P]
        k=int(np.argmax(res))
        if res[k]<=t+1e-9: return w
        P=P[:k]+P[k+1:]

def poroslp(a,t,poros=None):
    n=len(a); best=None
    for i in (poros if poros is not None else range(n)):
        x,_=lp_poros(a,i); z=len(pelanggar(a,x,t))
        if best is None or z<best[0]: best=(z,x)
    return best[1]

def jalankan(ns,reps,p,delta,eks,rng,poros_acak=None):
    t=1+delta
    for n in ns:
        tot={k:[0,0,0,0.] for k in ('poroslp','l1','ls','lsiter','milp')}  # langgar, tp, |keluaran|, waktu
        nr=0; opt=0; kalah=[]
        for rep in range(reps):
            a,rusak=bangkit(n,p,rng); nr+=len(rusak)
            if eks: o,_,ok=eksak(a,tl=120); assert ok; opt+=o
            for k in tot:
                if k=='milp' and not eks: continue
                t0=time.time()
                if k=='poroslp': w=poroslp(a,t,None if poros_acak is None else rng.sample(range(n),min(n,poros_acak)))
                elif k=='l1': w=l1(a)
                elif k=='ls': w=ls(a)
                elif k=='lsiter': w=lsiter(a,t)
                else: w=eksak_tol(a,t,R=(n-1)*(max(abs(v) for r in a for v in r)+t))[1]
                dt=time.time()-t0; V=pelanggar(a,w,t)
                tot[k][0]+=len(V); tot[k][1]+=len(V&rusak); tot[k][2]+=len(V); tot[k][3]+=dt
                if k=='poroslp': zp=len(V)
                if k=='lsiter': zl=len(V)
            if zp>zl: kalah.append((rep,zp,zl))
        print('n=%d, p=%.2f, delta=%.2f, %d matriks, %d penilaian dirusak%s'%(n,p,delta,reps,nr,(', OPT(1) total %d'%opt) if eks else ''))
        for k,(z,tp,m,dt) in tot.items():
            if k=='milp' and not eks: continue
            pr=tp/m if m else 1.; re=tp/nr if nr else 1.
            print('   %-8s langgar total %5d  presisi %.2f  perolehan %.2f  waktu rata-rata %.3fs'%(k,z,pr,re,dt/reps))
        print('   poroslp lebih buruk daripada lsiter pada %d dari %d matriks'%(len(kalah),reps), kalah[:5])

if __name__=='__main__':
    rng=random.Random(2332); m=sys.argv[1:] or ['kecil','besar']
    if 'kecil' in m:
        for p in (0.1,0.25):
            for d in (0.1,0.5):
                jalankan([5,7,9],30,p,d,True,rng)
    if 'besar' in m:
        for n in (20,50):
            jalankan([n],6,0.1,0.25,False,rng)
        jalankan([100],3,0.1,0.25,False,rng,poros_acak=10)
