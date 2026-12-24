"""Harga terburuk dua taraf P2(a,n) menurut Teorema 2, dan maksimumnya terhadap a."""
from math import sqrt
def P2(a,n): return min([n/a]+[max((a+t)/a,(t+a*(n-t))/n) for t in range(0,n-a)])
for n in [4,9,16,25,100,400,2500,10000]:
    r,a=max((P2(a,n),a) for a in range(1,min(n,int(4*sqrt(n)))+1)); print(n,a,round(r,4),round(r/sqrt(n),4))
