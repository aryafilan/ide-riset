"""Q.2: apakah tetapan 4 (sunting) tercapai? Setiap titik diganti salinan yang banyaknya menuju tak hingga.
Pada batas itu satu pivot dari kelas i memutus pasangan antarkelas (termasuk pasangan dalam satu kelas (i,i)),
kelasnya tidak habis, dan pasangan yang tersisa akhirnya diputus menurut ambang. Harapan eksak atas urutan kelas
(kelas sama besar). d bernilai bilangan bulat per Q; busur masuk bila 2d<Q. Pencarian mendaki atas (d,A)."""
import itertools, random, sys
from functools import lru_cache
Q=200
def layak(k,d):
    return all(d[i][l]<=d[i][j]+d[j][l] for i in range(k) for j in range(k) for l in range(k))
def tutup(k,d):
    for m in range(k):
        for i in range(k):
            for j in range(k): d[i][j]=min(d[i][j],d[i][m]+d[m][j])
    return d
def nilai(k,d,A):
    R=range(k)
    LP=sum(d[i][j] if A[i][j] else Q-d[i][j] for i in R for j in R)
    @lru_cache(None)
    def f(st,sisa):
        if not sisa:
            return sum((((st[i*k+j] if st[i*k+j]>=0 else (2*d[i][j]<Q))==1)!=bool(A[i][j])) for i in R for j in R)
        s=0
        for p in sisa:
            m=lambda i,j: st[i*k+j]==1 or (st[i*k+j]<0 and 2*d[i][j]<Q)
            b=list(st)
            for x in R:
                for y in R:
                    v=1 if m(x,p) and m(p,y) else 0 if (m(p,x) and not m(p,y)) or (m(y,p) and not m(x,p)) else None
                    if v is not None:
                        assert b[x*k+y] in(-1,v),'bentrok'; b[x*k+y]=v
            s+=f(tuple(b),tuple(q for q in sisa if q!=p))
        return s/len(sisa)
    return f((-1,)*(k*k),tuple(R)),LP
def rasio(k,d,A):
    e,l=nilai(k,d,A); return e*Q/l if l else 0
def main():
    rnd=random.Random(5); pil=[0,1,50,99,99,99,100,101,150,199,200]
    for hapus in(1,0):
        for k,ul in((2,60),(3,60),(4,40),(5,12)):
            best=(0,)
            for _ in range(ul):
                d=tutup(k,[[rnd.choice(pil) for _ in range(k)] for _ in range(k)])
                A=[[int(d[i][j]<Q and (hapus or rnd.random()<.5)) for j in range(k)] for i in range(k)]
                cur=rasio(k,d,A); gagal=0
                while gagal<(400 if k<5 else 150):
                    e=[r[:] for r in d]; B=[r[:] for r in A]
                    for _ in range(rnd.choice((1,1,2,3))):
                        i,j=rnd.randrange(k),rnd.randrange(k)
                        if rnd.random()<.6: e[i][j]=rnd.choice(pil)
                        else: B[i][j]^=1
                    e=tutup(k,e)
                    if hapus: B=[[int(e[i][j]<Q) and B[i][j] for j in range(k)] for i in range(k)]; e=[[e[i][j] if B[i][j] else Q for j in range(k)] for i in range(k)]
                    if not layak(k,e): gagal+=1; continue
                    v=rasio(k,e,B)
                    if v>cur+1e-12: gagal=0
                    else: gagal+=1
                    if v>=cur: d,A,cur=e,B,v
                if cur>best[0]: best=(cur,d,A)
            print('hapus' if hapus else 'sunting','kelas',k,'E/LP terbesar %.4f'%best[0],'d/200 =',best[1],'A =',best[2],flush=True)
main()
