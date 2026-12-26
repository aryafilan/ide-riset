"""Telaah mandiri aljabar Teorema 13-14 (L-004); tidak memakai dugaan6_tiga_taraf.py."""
import sympy as sp, itertools, random
from math import sqrt
a,y,c,R,s,u,d=sp.symbols('a y c R s u d',positive=True)
# kasus kedua: persamaan titik tetap -> kuadrat dalam sigma=y^2+a
e=((a-y*c)*(y-(a-1)*c)-c).subs(c,R*a*y/s)
e=sp.expand(sp.simplify(e*s**2/(a*y))).subs(y**2,s-a)
t=-(R-1)*s**2+R*(a-1)*(1+a*(R-1))*s-a**2*(a-1)*R**2
print('kuadrat sigma cocok (selisih 0):',sp.simplify(sp.expand(e+t)),'|',sp.simplify(sp.expand(e-t)))
dm=(u-1)/(u**2*(u+1)); A=u**2
print('diskriminan nol di d-:',sp.simplify((A-1)*(1+A*dm)**2-4*A**2*dm))
sg=(1+dm)*(A-1)*(1+A*dm)/(2*dm)
print('sigma/(a R) =',sp.factor(sp.simplify(sg/(A*(1+dm)))),'(harus > a)')
# minimum LP riwayat bintang pada N besar dibanding rumus: minimum langsung atas (t,s) tanpa rumus
def langsung(a_,y_,N):
    n=int(y_*sqrt(N)); best=9e99
    for i in range(401):
        tt=n*i//400
        # pilih s terbaik lewat keseimbangan k2 dan k3 (monoton berlawanan)
        lo,hi=0,N-1
        f2=lambda x:(a_*x+tt+a_*(n-tt))/n
        f3=lambda x:(a_*x+(N-x)*(tt+a_*(n-tt)))/N
        for _ in range(80):
            m=(lo+hi)//2
            if f3(m)>f2(m): lo=m
            else: hi=m
        for x in (0,lo,hi): best=min(best,max((a_+tt)/a_,f2(x),f3(x)))
    return best
for a_ in (2,3,4,5):
    ra=0
    for k in range(1,60):
        y_=k*a_/12; N=10**12; n=int(y_*sqrt(N))
        if n<a_: continue
        ra=max(ra,langsung(a_,y_,N)*(a_+n/a_-1+N/n-1)/N)
    q=sqrt(a_); print(a_,'nisbah terbesar langsung %.5f, rumus %.5f'%(ra,1+(q-1)/(a_*(q+1))))
