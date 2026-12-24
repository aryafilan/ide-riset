import random,time,signal
from fractions import Fraction as F
from pohon_label import ada,harga
class T(Exception):pass
def h(*a): raise T()
signal.signal(signal.SIGALRM,h)
random.seed(5);best=F(6,5);t0=time.time();n=to=0
while time.time()-t0<270:
    m=random.randint(4,6);D=tuple(sorted(random.sample(range(2,22),m)))
    signal.alarm(5)
    try:
        r=ada(D,best)[0]   # tak ada pada R=best => harga > best
        if r is None:
            signal.alarm(60);best=harga(D)[0];print(best,float(best),D,flush=True)
    except T: to+=1
    finally: signal.alarm(0)
    n+=1
print("barisan",n,"lewat waktu",to,"terbaik",best)
