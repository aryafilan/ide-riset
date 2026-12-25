"""L-004, sesi 2026-12-25 20.32 WIB: uji Teorema 7 (batas profil) dan Teorema 8 (N/ln N).
Konstruksi profil: V=prod [n_i], n_1<=...<=n_m; pada G_j p~q bila p_i!=q_i untuk semua i>=j.
Teorema 7: n_m <= k_1 + sum_{j>=2} (k_j-k_{j-1})/n_{j-1} bila syarat (S) berlaku:
  sum_{i!=i', i,i' in [j-1,m-1]} 1/(n_i n_i') <= 1/n_{j-1} untuk j=2..m.
Pakai: python3 batas_profil.py sat | acak | asimtotik"""
import sys, itertools, random, math, time
from fractions import Fraction as F
from collections import defaultdict

def syarat(n):
    m=len(n)
    return all(sum(F(1,n[i]*n[k]) for i in range(j,m-1) for k in range(j,m-1) if i!=k)<=F(1,n[j]) for j in range(m-1))
def ruas_kanan(n,k): return k[0]+sum(F(k[j]-k[j-1],n[j-1]) for j in range(1,len(n)))
def bawah(n): return F(n[-1])/(n[0]+sum(F(n[j],n[j-1])-1 for j in range(1,len(n))))

def sat():
    from telaah_konstruksi_t1 import layak
    for n in [(2,3,3),(2,2,3),(2,3,4),(2,2,4),(2,3,5),(3,3,4),(2,2,2,3),(2,2,2,2)]:
        m=len(n); V=list(itertools.product(*[range(x) for x in n]))
        adj=[[(u,v) for u,v in itertools.combinations(range(len(V)),2)
              if all(V[u][i]!=V[v][i] for i in range(j,m))] for j in range(m)]
        t0=time.time(); lay=0; tak=0; langgar=[]; ketat=0
        rng=[range(n[j],2*n[-1]+1) for j in range(m)]
        ok=set(); no=set()
        for k in sorted(itertools.product(*rng),key=sum):
            if any(k[j]<k[j-1] for j in range(1,m)): continue
            if any(all(a<=b for a,b in zip(o,k)) for o in ok): continue
            if layak(V,adj,list(k)):
                ok.add(k)
                if ruas_kanan(n,k)<n[-1]: langgar.append(k)
                if ruas_kanan(n,k)==n[-1]: ketat+=1
            else: tak+=1
            if time.time()-t0>240: break
        selesai=time.time()-t0<=240
        h=min(max(F(a,b) for a,b in zip(k,n)) for k in ok) if ok else None
        print(n,"syarat S",syarat(n),"| minimal layak",sorted(ok)[:8],"| taklayak",tak,
              "| pelanggaran",langgar,"| tepat sama",ketat,"| harga",h,"batas bawah",bawah(n),
              "" if selesai else "(TERHENTI WAKTU)",flush=True)

def rantai_acak(n,rng):
    """pewarnaan berjenjang acak: kelas = keluarga saling berpotongan maksimal serakah;
    sebagian dimulai dari bentuk Hilton-Milner agar kasus buruk ikut teruji"""
    m=len(n); V=list(itertools.product(*[range(x) for x in n]))
    bagian=[V]; k=[]; riw=[]
    for j in range(m):
        baru=[]
        for X in bagian:
            sisa=X[:]; mode=rng.random()
            while sisa:
                rng.shuffle(sisa)
                if mode<.4: # utamakan satu warna taraf m
                    c=sisa[0][-1]; sisa.sort(key=lambda p:p[-1]!=c)
                    if rng.random()<.5:
                        z=[i for i,p in enumerate(sisa) if p[-1]!=c]
                        if z: sisa.insert(0,sisa.pop(rng.choice(z)))
                elif mode<.8:
                    i=rng.randrange(j,m); c=sisa[0][i]; sisa.sort(key=lambda p:p[i]!=c)
                K=[]; S=[]
                for p in sisa:
                    (K if all(any(p[i]==q[i] for i in range(j,m)) for q in K) else S).append(p)
                baru.append(K); sisa=S
        bagian=baru; k.append(len(baru)); riw.append(baru)
    return k,riw

def acak():
    rng=random.Random(7)
    for n,rep in [((2,3,4),1500),((2,4,8),300),((3,4,5),600),((3,3,3),1500),((4,6,9),60),((2,4,6,8),25),((3,4,8,8),25)]:
        m=len(n); assert syarat(n),n
        tot=math.prod(n); lang=0; langL=0; mn=9
        for _ in range(rep):
            k,riw=rantai_acak(n,rng)
            q=ruas_kanan(n,k)/n[-1]; mn=min(mn,float(q)); lang+=q<1
            for j in range(m-1):       # lema: bagian bukan-utama kelas taraf j+1
                for Y in riw[j]:
                    d=defaultdict(int)
                    for p in Y: d[p[-1]]+=1
                    s=sorted(d.values(),reverse=True)
                    if len(s)>1 and F(s[1],tot)>F(1,n[-1]*n[j]): langL+=1
        print(n,rep,"rantai | pelanggaran lema",langL,"| pelanggaran Teorema 7",lang,"| ruas kanan/N terkecil %.3f"%mn,flush=True)

def skema(chi,q):
    """rasio skema dengan s_1=R chi_1, s_i=R(x_i-1) dibulatkan, kelompok 1..q"""
    m=len(chi); N=chi[-1]; c=[1]+chi
    w=[F(chi[0])]+[F(chi[i],chi[i-1])-1 for i in range(1,q)]
    D=10**30; w=[-(-x.numerator*D//x.denominator) for x in w]  # pembulatan ke atas pada 1e-30
    R=F(N,sum(w)); s=[]; sisa=N
    for x in w:
        t=min(sisa,math.ceil(R*x)); s.append(t); sisa-=t
    assert sisa==0
    return max(F(sum(s[i]*c[i] for i in range(min(l,q)))+sum(c[i] for i in range(l,q) if s[i]),chi[l-1]) for l in range(1,m+1))

def asimtotik():
    print("N=10^e | batas bawah*lnN/N (terbaik atas delta, B) | skema*lnN/N pada profil itu | skema terburuk pada profil acak")
    rng=random.Random(3)
    for e in (6,12,24,48):
        N=10**e; best=(0,)
        for d in (.02,.05,.1,.2,.4,.7,1,1.7):
            C=((1+d)/d)**2
            for B in (2,3,5,10,20,50,100,300,1000,3000):
                n=[N]
                while True:
                    t=-(-n[-1]*1000//round(1000*(1+d)))
                    if t<B or t>=n[-1]: break
                    n.append(t)
                n=n[::-1]
                if len(n)<2: continue
                # syarat (S) cukup dari (sum_{i>=j}1/n_i)^2 <= 1/n_j
                a=0; ok=True
                for x in reversed(n[:-1]):
                    a+=1/x; ok&= a*a<=1/x
                if not ok: continue
                v=1/(n[0]+sum(n[i]/n[i-1]-1 for i in range(1,len(n))))*math.log(N)
                if v>best[0]: best=(v,d,B,n)
        sk=lambda ch:float(min(skema(ch,q) for q in range(1,len(ch)+1) if q==1 or q==len(ch) or ch[q-1]*10000*len(ch)>=N)/N)
        ac=0
        for _ in range(40):
            b=rng.uniform(1.05,6); ch=[N]
            while ch[-1]>1:
                ch.append(int(ch[-1]/rng.uniform(1.02,b)))
            ch=sorted(set(x for x in ch if x>0))
            # pengelompokan taraf dengan faktor 1+g, g terbaik
            r=1e999
            for g in (0,.05,.1,.2,.4,.8):
                top=[];i=0;f=1
                while i<len(ch):
                    k=i
                    while k+1<len(ch) and ch[k+1]<=(1+g)*ch[i]: k+=1
                    top.append(ch[k]); f=max(f,ch[k]/ch[i]); i=k+1
                r=min(r,f*sk(top))
            ac=max(ac,r*math.log(N))
        print(e,"%.4f (delta %s, B %s)"%best[:3],"%.4f"%(sk(best[3])*math.log(N)),"%.4f"%ac,flush=True)
{"sat":sat,"acak":acak,"asimtotik":asimtotik}[sys.argv[1]]()
