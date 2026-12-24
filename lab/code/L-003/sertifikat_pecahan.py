"""Sertifikat eksak (bilangan rasional) batas bawah harga pecahan f_m.
Dari c, cari bobot tipe w, lalu dual y pada sisi tipe. Syarat dual: untuk setiap titik v dan taraf i,
 sum_{e memuat v, t(e)>=i} y_e <= w_v C_i, C_i = c_i+...+c_m.
Maka setiap rantai pecahan memenuhi sum c_j w.x_j >= sum y, sedangkan sum c_j tau_j <= sum c_j w(C_j).
Pakai: python3 sertifikat_pecahan.py c1,c2,..."""
import sys
from fractions import Fraction as Q
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix
from tipe_pecahan_ringkas import bangun,nilai
c=np.array(list(map(float,sys.argv[1].split(','))));m=len(c)
F,w,X,M,_=nilai(c,bangun(m))
import os; D=int(os.environ.get("PRESISI","1000000"))
T=[S for S in range(1<<m) if w[S]>1e-7*(1000000/D)]
cq=[Q(round(x*D),D) for x in c]; wq=[Q(round(w[S]*D),D) for S in T]
T=[S for S,x in zip(T,wq) if x>0]; wq=[x for x in wq if x>0]
CC=[sum(cq[i:]) for i in range(m)]
E=[]
for a in range(len(T)):          # sisi kiri a, kanan b; semua pasangan berurutan
    for b in range(len(T)):
        u=T[a]|T[b];t=m
        while t>0 and u>>(t-1)&1:t-=1
        if t<m:E.append((a,b,t))
N=len(T);R=[];K=[]
for k,(a,b,t) in enumerate(E):
    for i in range(t+1): R+=[a*m+i,(N+b)*m+i];K+=[k,k]
rhs=[float(wq[v%N]*CC[i]) for v in range(2*N) for i in range(m)]
s=linprog(-np.ones(len(E)),A_ub=csr_matrix((np.ones(len(R)),(R,K)),shape=(2*N*m,len(E))),b_ub=rhs,bounds=(0,None),method='highs')
y=[Q(max(0,int(v*10**9)),10**9) for v in s.x]
use=[Q(0)]*(2*N*m)
for k,(a,b,t) in enumerate(E):
    if y[k]:
        for i in range(t+1): use[a*m+i]+=y[k];use[(N+b)*m+i]+=y[k]
g=max(use[v*m+i]/(wq[v%N]*CC[i]) for v in range(2*N) for i in range(m)); g=max(g,Q(1))
atas=sum(y)/g; bawah=2*sum(cq[j]*sum(x for S,x in zip(T,wq) if S>>j&1) for j in range(m))
r=atas/bawah
print('m',m,'LP',round(F,6),'tipe',N,'sisi dual terpakai',sum(v>0 for v in y),'BATAS BAWAH EKSAK',float(r),
 '> 1.58198 (e/(e-1)=1.581976...):',r>Q(158198,100000))
if len(sys.argv)>2:   # simpan sertifikat untuk diperiksa ulang secara mandiri (periksa_sertifikat.py)
    import json
    from math import lcm
    data=dict(m=m,c=[str(x) for x in cq],tipe=T,w=[str(x) for x in wq],
              sisi=[[a,b,t,str(v/g)] for (a,b,t),v in zip(E,y) if v])
    json.dump(data,open(sys.argv[2],'w'))
