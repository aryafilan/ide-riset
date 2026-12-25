"""Lanjutan telaah_konstruksi_t1.py: uji kelayakan dari atas untuk (a,m)=(2,3)."""
import sys, time
from fractions import Fraction
from telaah_konstruksi_t1 import konstruksi, layak
V,adj=konstruksi(2,3); chi=[2,4,8]
for r in [Fraction(x) for x in sys.argv[1:]]:
    k=[int(r*c) for c in chi]; t0=time.time()
    print("r",r,"k",k,"->",layak(V,adj,k),"(%.0fs)"%(time.time()-t0),flush=True)
