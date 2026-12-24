"""Cetak tipe berbobot positif pada optimum dual LP Teorema 6 untuk c tertentu. Pakai: python3 dukungan_tipe.py c1,c2,..."""
import sys;sys.path.insert(0,'.')
from tipe_pecahan_ringkas import *
c=np.array(list(map(float,sys.argv[1].split(','))));m=len(c)
F,w,X,M,_=nilai(c,bangun(m));print('F',F)
tot=sum(w[S]*(c@M[:,S]) for S in range(1<<m))
for S in range(1<<m):
    if w[S]>1e-6:
        print(''.join('1' if S>>j&1 else '.' for j in range(m)),round(w[S]/tot,4),' x:',X[:,S].round(3).tolist())
