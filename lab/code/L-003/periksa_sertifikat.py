"""Pemeriksa mandiri sertifikat batas bawah harga pecahan (Teorema 8). Tidak memakai LP.
Berkas: m, c (rasional), tipe (bitmask), w (rasional), sisi [kiri, kanan, t, y].
Graf: dua salinan setiap tipe; kiri a dan kanan b disambung pada taraf t terkecil dengan
{t..m-1} termuat dalam T[a] | T[b]. Diperiksa ulang: taraf setiap sisi, y >= 0, dan
syarat dual sum_{e memuat v, t(e) >= i} y_e <= w_v (c_i+...+c_{m-1}).
Batas bawah = sum y / (2 sum_j c_j sum_{S memuat j} w_S)."""
import sys,json
from fractions import Fraction as Q
d=json.load(open(sys.argv[1]));m=d['m'];c=[Q(x) for x in d['c']];T=d['tipe'];w=[Q(x) for x in d['w']];N=len(T)
assert all(x>0 for x in c) and all(x>0 for x in w)
CC=[sum(c[i:]) for i in range(m)];use={}
def taraf(u):
    t=m
    while t>0 and u>>(t-1)&1:t-=1
    return t
tot=Q(0)
for a,b,t,y in d['sisi']:
    y=Q(y);assert y>=0 and taraf(T[a]|T[b])==t<m
    tot+=y
    for i in range(t+1):
        for v in (('L',a),('R',b)): use[v,i]=use.get((v,i),0)+y
for (v,i),u in use.items(): assert u<=w[v[1]]*CC[i],(v,i)
bawah=2*sum(c[j]*sum(x for S,x in zip(T,w) if S>>j&1) for j in range(m))
r=tot/bawah;print('m',m,'tipe',N,'sisi',len(d['sisi']),'batas bawah eksak',float(r),'>e/(e-1):',r>Q(158198,100000))
