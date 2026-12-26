"""L-005, sesi 2026-12-26 20.32 WIB: gadget tanpa unsur antara, dan batas atas 10/delta.
Gadget baru: busur uv menjadi satu pasangan (u+, v-) dengan a=1, sehingga x_{v-} >= x_{u+} - delta.
Pelanggaran pasangan busur ditiru dengan menghapus ekor busur (penghapusan titik campuran = penghapusan titik).
Mode:
  gadget  : OPT gadget = penghapusan titik minimum (lintasan k titik) pada DAG kecil.
  jendela : delta minimum agar lintasan P titik layak >= (P*theta-1)/(2P+2) (batas bukti baru).
  selimut : k=2 dengan delta=0.16<1/6: OPT >= tau dan S (+ ekor busur dilanggar) selimut titik.
  atas    : algoritma poros+LP; cek ketaksamaan bukti LP_i+3 r_i <= 4(OPT-d)+3d(n-2) dan keluaran <= 10/delta OPT.
"""
import sys, random, itertools
import numpy as np
sys.path.insert(0, __file__.rsplit('/',1)[0])
from scipy.optimize import linprog
from revisi_paling_sedikit import eksak, lp_poros, langgar, matriks, hapus_titik
from reduksi_selimut_titik import eksak_tol, tau
E=1e-6

def gadget2(nv,busur,k,H):
    th=1/(k-1); nama=[('in',v) for v in range(nv)]+[('out',v) for v in range(nv)]+[('A',h) for h in range(H)]+[('B',h) for h in range(H)]
    ix={x:i for i,x in enumerate(nama)}; n=len(nama); a=[[0.]*n for _ in range(n)]
    def beri(x,y,c): a[ix[x]][ix[y]]=c; a[ix[y]][ix[x]]=-c
    for x in nama:
        if x[0] in 'AB': continue
        for h in range(H): beri(('A',h),x,.5); beri(('B',h),x,-.5)
    for g in range(H):
        for h in range(H): beri(('A',g),('B',h),-1)
    for v in range(nv): beri(('in',v),('out',v),1+th)
    for u,v in busur: beri(('out',u),('in',v),1)
    return a

def uji_gadget(rng):
    c=0
    for nv,k in [(3,2),(3,3),(4,2),(4,3),(4,4),(5,2),(5,3),(5,4),(6,3)]:
        for _ in range(3):
            B=[(u,v) for u in range(nv) for v in range(u+1,nv) if rng.random()<.6]
            r=hapus_titik(nv,B,k); a=gadget2(nv,B,k,r+1); o,_,ok=eksak(a,batas=6,tl=200)
            print('titik',nv,'k',k,'busur',len(B),'unsur',len(a),'hapus',r,'revisi',o,'optimal' if ok else 'BATAS WAKTU')
            assert ok and o==r; c+=1
    print(c,'gadget lolos')

def jendela():
    for k in (2,3,4,6,10):
        for P in (k,k+1,2*k,5*k,20*k):
            a=gadget2(P,[(i,i+1) for i in range(P-1)],k,1); n=len(a); A=[];b=[]
            for i in range(n):
                for j in range(i+1,n):
                    for z in (1,-1):
                        r=[0]*(n+1); r[j]=z; r[i]=-z; r[n]=-1; A.append(r); b.append(1+z*a[i][j])
            s=linprog([0]*n+[1],A_ub=np.array(A),b_ub=b,bounds=[(None,None)]*n+[(0,None)],method='highs')
            t=1/(k-1); bw=max(0,(P*t-1)/(2*P+2)); print('k',k,'P',P,'delta minimum %.5f, batas bukti %.5f, theta/2 %.5f'%(s.fun,bw,t/2)); assert s.fun>=bw-1e-7

def selimut(rng):
    graf=[(2,[(0,1)]),(3,[(0,1),(1,2),(0,2)]),(4,[(0,1),(1,2),(2,3),(3,0)]),(4,[(i,j) for i in range(4) for j in range(i+1,4)])]
    for _ in range(8):
        nv=rng.randint(3,6); E_=[(u,v) for u in range(nv) for v in range(u+1,nv) if rng.random()<.5]
        if E_: graf.append((nv,E_))
    for nv,E_ in graf:
        B=[(u,v) if rng.random()<.5 else (v,u) for u,v in E_]
        t=tau(nv,E_); a=gadget2(nv,B,2,t+1); d=0.16
        o1,_=eksak_tol(a,1+E); ob,x=eksak_tol(a,1+d)
        I=lambda v:v; O=lambda v:nv+v
        S={v for v in range(nv) if abs(a[I(v)][O(v)]-(x[O(v)]-x[I(v)]))>1+d+1e-6}
        S|={u for u,v in B if abs(a[O(u)][I(v)]-(x[I(v)]-x[O(u)]))>1+d+1e-6}
        ok=all(u in S or v in S for u,v in E_)
        print('titik',nv,'sisi',len(E_),'tau',t,'OPT(1)',o1,'OPT(1.16)',ob,'|S|',len(S),'selimut',ok)
        assert o1==t and ob>=t and (ob>t or (ok and len(S)<=ob))
        if nv==2: print('   OPT(1.17), OPT(1.2), OPT(1.25):',[eksak_tol(a,1+dd)[0] for dd in (0.17,0.2,0.25)])

def atas(rng):
    D=[3,2,1,.5,.25,.1]; mx={d:0 for d in D}; c=0; ketat=0
    for t in range(300):
        n=rng.randint(5,8); j=t%4
        if j==0:
            w=[rng.uniform(-3,3) for _ in range(n)]
            a=matriks(n,lambda i,k:w[k]-w[i]+(rng.uniform(-6,6) if rng.random()<.25 else rng.uniform(-1,1)))
        elif j==1: a=matriks(n,lambda i,k:rng.choice([-1.5,-1.2,-1,-.5,0,.5,1,1.2,1.5,3,-3]))
        elif j==2:
            w=[rng.uniform(-1,1) for _ in range(n)]
            a=matriks(n,lambda i,k:w[k]-w[i]+rng.choice([-1,1,1.15,-1.15,2.5]))
        else: a=matriks(n,lambda i,k:rng.choice([1.05,1.2,-1.05,-1.2,0,2.2]))
        o,w,ok=eksak(a); assert ok
        w=w-w[0]
        B={(i,k) for i in range(n) for k in range(i+1,n) if abs(a[i][k]-(w[k]-w[i]))>1+1e-5}
        assert len(B)<=o
        deg=[sum(1 for p in B if i in p) for i in range(n)]; i=min(range(n),key=lambda v:deg[v]); d=deg[i]
        assert d<=2*o/n+1e-9
        x,lp=lp_poros(a,i)
        r=sum(abs(a[j][k]-(a[i][k]-a[i][j]))>3+E for j in range(n) for k in range(j+1,n) if i not in (j,k))
        kanan=4*(len(B)-d)+3*d*(n-2)
        assert lp+3*r<=kanan+1e-6, (lp,r,kanan); ketat=max(ketat,(lp+3*r)/kanan if kanan else 0)
        L=[lp_poros(a,v)[0] for v in range(n)]
        for dd in D:
            z=min(langgar(a,y,1+dd) for y in L); assert z<=10/dd*o+1e-6
            if o: mx[dd]=max(mx[dd],z/o)
        c+=1
    print(c,'instance lolos; (LP+3r)/batas terbesar %.3f'%ketat)
    for dd in D: print('  delta',dd,'nisbah terbesar %.2f, batas %.2f'%(mx[dd],10/dd))

if __name__=='__main__':
    rng=random.Random(2032); m=sys.argv[1:] or ['jendela','gadget','selimut','atas']
    if 'jendela' in m: jendela()
    if 'gadget' in m: uji_gadget(rng)
    if 'selimut' in m: selimut(rng)
    if 'atas' in m: atas(rng)
