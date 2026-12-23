from fractions import Fraction as Fr
from itertools import product
def F(w,x,y):
    s=lambda f,z:sum(wi*wi*f(zi) for wi,zi in zip(w,z))
    m=lambda z:z*z; p=lambda z:(1-z)**2
    return s(m,x)*s(p,y)-s(m,y)*s(p,x)
x=[Fr(1),Fr(0),Fr(6,10)];
for yn in (Fr(58,100),Fr(59,100),Fr(55,100)):
  for w1 in (Fr(101,100),Fr(102,100)):
    y=[Fr(1,2),Fr(1,2),yn]
    T=[Fr(i,20) for i in range(0,81)]
    sg=''.join('+' if F([w1,1,t],x,y)>0 else '-' for t in T)
    print(yn,w1,sg)
# vertices-only check, exact, strict box; all ideals 0 and 1 are attained when two reference alternatives exist
y=[Fr(1,2),Fr(1,2),Fr(59,100)]
for lo,hi in ((Fr(1,10),Fr(4)),(Fr(1,10),Fr(8))):
  for a,b in ((Fr(101,100),Fr(102,100)),):
    V=[F([p,1,q],x,y) for p,q in product((a,b),(lo,hi))]; print(lo,hi,[float(v) for v in V],float(F([a,1,Fr(1)],x,y)),float(F([a,1,Fr(3,2)],x,y)))
