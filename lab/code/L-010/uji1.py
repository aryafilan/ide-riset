import numpy as np, sys
from mcc_eksak import *
rng=np.random.default_rng(1)
cnt=0; worst=1; ex=None; tot=0
for it in range(int(sys.argv[1])):
    n=rng.integers(3,7)
    o=rng.random(n); c=rng.choice([1,1,1,10,100],n)*rng.random(n)
    w=rng.dirichlet(np.ones(n)*0.5); eps=rng.uniform(0.02,0.2)
    v,y,p=exact(o,c,w,eps); vo=ordered(o,c,w,eps); tot+=1
    if vo>v+1e-9:
        cnt+=1
        if v>1e-9 and vo/v>worst: worst=vo/v; ex=(o,c,w,eps,v,vo,p,y)
print("instans",tot,"urutan-o tidak optimal",cnt,"rasio terburuk",worst)
if ex:
    o,c,w,eps,v,vo,p,y=ex
    np.set_printoptions(precision=4,suppress=True)
    print("o",o,"\nc",c,"\nw",w,"\neps",eps,"\nopt",v,"urutan-o",vo,"\nperm",p,"y",y)
