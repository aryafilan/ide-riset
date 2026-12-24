"""Varian sesi 23.32 WIB: sama dengan batas_atas_f3.py, tetapi segitiga yang seluruhnya berada pada kotak R
(c_2/c_1 dalam [14/10,2], c_3/c_1 dalam [15/10,21/10]) diterima lewat bukti_kotak_f3.py, dan alpha' < alpha_3.
Batas atas f_3 <= alpha' yang dapat diperiksa (L-003, sesi 2026-12-24 17.32 WIB).
Simpleks bobot taraf c dibagi segitiga secara adaptif. Untuk tiap segitiga dipakai satu rantai pecahan
x dari LP pada titik beratnya, dibulatkan KE ATAS ke kelipatan 2^-K. Pembulatan ke atas mempertahankan
semua syarat kelayakan (semuanya berbentuk >=, monoton, atau jumlah >= 1), dan kelayakan tetap diperiksa
ulang secara eksak. Syarat sum_j c_j x_j(S) <= alpha' c(S) linear dalam c, sehingga cukup diperiksa
pada ketiga titik sudut segitiga (aritmetika pecahan eksak).
Dekat batas simpleks satu rantai tidak cukup (titik sudut memaksa nilai nol yang saling bertentangan).
Daerah itu ditangani Lema T dan Lema D pada catatan L-003:
 (D) bila c_k <= (9/100) c_j untuk semua j != k, maka Phi_3(c) <= 4/3 + 9/100 (buang taraf k);
 (T) bila c_k >= (71/100) sum c, maka Phi_3(c) <= max(4/3, 1 + 29/71).
Segitiga yang seluruh titik sudutnya memenuhi salah satu syarat linear itu diterima tanpa LP.
Pakai: python3 batas_atas_f3.py [alpha' sebagai pecahan, bawaan 14236875/10000000]"""
import sys
from fractions import Fraction as Fr
import numpy as np
import tipe_pecahan_ringkas as T
T.METODE='highs-ds'
m=3;n=1<<m;K=34
P=T.bangun(m);A,b,tot=P;Ad=A.tocsr()
alpha=Fr(sys.argv[1]) if len(sys.argv)>1 else Fr(14236875,10**7)
from scipy.optimize import linprog
from scipy.sparse import csr_matrix, vstack
def rantai(Vs):
    """Satu LP: rantai x yang meminimumkan F serentak pada ketiga titik sudut."""
    rows=[];cols=[];vals=[];r=0
    for c in Vs:
        cf=[float(v) for v in c]
        for S in range(n):
            for j in range(m):
                if cf[j]: rows.append(r);cols.append(j*n+S);vals.append(cf[j])
            cs=sum(cf[j] for j in range(m) if S>>j&1)
            if cs: rows.append(r);cols.append(tot);vals.append(-cs)
            r+=1
    B=csr_matrix((vals,(rows,cols)),shape=(r,tot+1));o=np.zeros(tot+1);o[-1]=1
    sol=linprog(o,A_ub=vstack([A,B]).tocsr(),b_ub=np.concatenate([b,np.zeros(r)]),bounds=(0,None),method='highs-ds')
    if sol.status!=0: return None
    x=sol.x
    for nol in (1e-11,-1.0):   # coba dulu nilai sangat kecil dijadikan nol, lalu pembulatan ke atas murni
        q=[Fr(int(np.ceil(v*2**K-1e-6)),2**K) if v>nol else Fr(0) for v in x[:tot]]
        if layak(q): return [[q[j*n+S] for S in range(n)] for j in range(m)]
    return None
def layak(q):
    """Periksa eksak: A q <= b dan q >= 0 (baris A berkoefisien bulat)."""
    if min(q)<0: return False
    for i in range(Ad.shape[0]):
        s=sum(Fr(int(Ad.data[k]))*q[Ad.indices[k]] for k in range(Ad.indptr[i],Ad.indptr[i+1]) if Ad.indices[k]<tot)
        if s>int(b[i]): return False
    return True
def lolos(X,V):
    for c in V:
        for S in range(n):
            if sum(c[j]*X[j][S] for j in range(m))>alpha*sum(c[j] for j in range(m) if S>>j&1): return False
    return True
EPS=Fr(9,100);DOM=Fr(71,100)
assert Fr(4,3)+EPS<=alpha and 1+(1-DOM)/DOM<=alpha
def dalam_R(V):
    return all(v[0]>0 and Fr(14,10)*v[0]<=v[1]<=2*v[0] and Fr(15,10)*v[0]<=v[2]<=Fr(21,10)*v[0] for v in V)
def tertangani(V):
    for k in range(m):
        if all(all(v[k]<=EPS*v[j] for j in range(m) if j!=k) for v in V): return True
        if all(v[k]>=DOM*sum(v) for v in V): return True
    return False
tumpuk=[[(Fr(1),Fr(0),Fr(0)),(Fr(0),Fr(1),Fr(0)),(Fr(0),Fr(0),Fr(1))]];banyak=0;dalam=0;gagal=0
while tumpuk:
    V=tumpuk.pop();langkah=globals().get('langkah',0)+1;globals()['langkah']=langkah
    if langkah%100==0: print(langkah,len(tumpuk),banyak,gagal,dalam,file=sys.stderr,flush=True)
    if dalam_R(V): banyak+=1;kotak=globals().get('kotak',0)+1;globals()['kotak']=kotak;continue
    if tertangani(V): banyak+=1;lemma=globals().get('lemma',0)+1;globals()['lemma']=lemma;continue
    X=rantai(V)
    if X is not None and lolos(X,V): banyak+=1;continue
    if X is None: gagal+=1
    a,b_,c_=V;mid=lambda u,v:tuple((u[j]+v[j])/2 for j in range(m))
    ab,bc,ca=mid(a,b_),mid(b_,c_),mid(c_,a)
    tumpuk+= [[a,ab,ca],[ab,b_,bc],[ca,bc,c_],[ab,bc,ca]]
    dalam=max(dalam,max(abs(float(a[j]-b_[j])) for j in range(m)))
print('lewat kotak R',globals().get('kotak',0));print('alpha\'=',alpha,float(alpha),'segitiga lolos',banyak,'lewat lema',globals().get('lemma',0),'pembulatan tak layak',gagal)
print('TERBUKTI: Phi_3(c) <= alpha\' < alpha_3 di luar R; bersama bukti_kotak_f3.py: f_3 <= alpha_3')
