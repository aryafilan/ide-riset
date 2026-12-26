"""L-005, sesi 2026-12-27 02.32 WIB: uji cara gabungan (rencana langkah berikutnya butir 2).
gabungan = keluaran dengan pelanggaran paling sedikit di antara poroslp (Proposisi 5), l1, dan lsiter.
Jaminan Proposisi 5 tetap berlaku untuk gabungan karena pemilihan memakai banyak pelanggaran yang dapat dihitung.
Data: pembangkit `bangkit` dari percobaan_ahp.py (skala Saaty, rho=1.5), p=0.10, delta=0.25.
"""
import sys, random, time
sys.path.insert(0, __file__.rsplit('/',1)[0])
from percobaan_ahp import bangkit, pelanggar, l1, lsiter, poroslp

def satu(a,t,rng,poros):
    n=len(a); hasil={}
    for k in ('poroslp','l1','lsiter'):
        t0=time.time()
        if k=='poroslp': w=poroslp(a,t,None if poros is None else rng.sample(range(n),min(n,poros)))
        elif k=='l1': w=l1(a)
        else: w=lsiter(a,t)
        hasil[k]=(len(pelanggar(a,w,t)),time.time()-t0)
    hasil['gabungan']=(min(v[0] for v in hasil.values()),sum(v[1] for v in hasil.values()))
    return hasil

if __name__=='__main__':
    rng=random.Random(227); t=1.25
    for n,reps,poros in ((20,10,None),(50,6,None),(100,3,10)):
        tot={}; pemenang={'poroslp':0,'l1':0,'lsiter':0}; nr=0
        for r in range(reps):
            a,rusak=bangkit(n,0.10,rng); nr+=len(rusak)
            h=satu(a,t,rng,poros)
            for k,(z,dt) in h.items(): tot.setdefault(k,[0,0.]); tot[k][0]+=z; tot[k][1]+=dt
            m=h['gabungan'][0]
            for k in pemenang:
                if h[k][0]==m: pemenang[k]+=1
        print('n=%d, %d matriks, %d penilaian dirusak'%(n,reps,nr))
        for k,(z,dt) in tot.items(): print('   %-9s langgar total %5d  waktu rata-rata %.2fs'%(k,z,dt/reps))
        print('   banyak matriks tempat tiap metode mencapai nilai gabungan:',pemenang)
