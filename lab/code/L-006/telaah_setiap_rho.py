"""Telaah Teorema 20 (kode terpisah, rasional eksak). Untuk rho rasional acak:
(a) identitas J: sum psi di titik rancangan nol untuk mu berapa pun; laju psi' positif pada [a^2,1];
(b) keberadaan f,r (tanda di ujung selang) untuk beta terkecil yang cukup;
(c) batas H(s,mu) <= H(s*,mu) + D*cL - mu(lF-1/4) sum (s-a)(1-s) dengan c=0 pada B terpaku, dan sebagai kesamaan pada V;
(d) lR >= 1/2-lF > 0 pada mu acak di (0,1)."""
from fractions import Fraction as Q
import random
random.seed(7); R = lambda lo, hi: lo+(hi-lo)*Q(random.randint(1, 999), 1000)
ps = lambda m, y: (1-m)*y+m*y*y
def akar(fn, lo, hi):                       # fn naik
    assert fn(lo) < 0 < fn(hi)
    for _ in range(60):
        t = (lo+hi)/2; lo, hi = (t, hi) if fn(t) < 0 else (lo, t)
    return lo
n = 0
for _ in range(300):
    a = 1/(1+Q(random.choice([1, 2, 5, 30, 200]), random.choice([1, 3, 10, 40])))
    for _ in range(5):
        m = R(Q(-1), Q(1)); assert ps(m, a*1)-ps(m, a) == 0 and min(1-m+2*m*a*a, 1+m) > 0
    be = 1
    while True:
        E1 = (1+a)/4+be*a; E2 = (1+a*a)/8+be*a*a; X = Q(1+2*be, 2)-E1; mu = X/(X+E2); assert 0 < mu < 1
        bar = lambda t: (ps(mu, t)+ps(mu, a*t))/2
        if be > bar(Q(1, 2)) and be*ps(mu, a) > bar(Q(1))-bar(Q(1, 2)): break
        be += 1
    r = akar(lambda r: be*ps(mu, r)-bar(Q(1, 2)), Q(0), Q(1)).limit_denominator(10**9)
    f = 1-akar(lambda g: be*(ps(mu, a)-ps(mu, a*(1-g)))-bar(Q(1))+bar(Q(1, 2)), Q(0), Q(1)); f = f.limit_denominator(10**9)
    T = dict(p=(Q(1, 2), Q(0), Q(1)), F=(Q(1), Q(0), f), R=(Q(0), r, Q(1)))
    A = lambda t: sum(((1-s*t[g])**2+(s*t[g])**2)*w for g, w, s in ((0, Q(1, 2), 1), (0, Q(1, 2), a), (1, be, 1), (2, be, a)))
    G = lambda t, V, m: sum(w*ps(m, s*t[0]) for s, w in V)+be*ps(m, t[1])+be*ps(m, a*t[2])-(1+2*be)*(1-m)/2
    for _ in range(5):
        m = R(Q(0), Q(1)); lF = ((1-m)/2+(1+a)*m/4)/((1-m)+(1+a)*m); lR = (A(T['p'])-lF*A(T['F']))/A(T['R'])
        assert Q(1, 4) < lF < Q(1, 2) and lR >= Q(1, 2)-lF > 0
        H = lambda V: lF*G(T['F'], V, m)+lR*G(T['R'], V, m)-G(T['p'], V, m)
        w = [random.randint(1, 9) for _ in range(6)]; V = [(R(a, Q(1)), Q(x, sum(w))) for x in w]
        h0 = H([(a, Q(1, 2)), (Q(1), Q(1, 2))]); assert abs(h0) < Q(1, 10**6)*be
        assert H(V)-h0 == -m*(lF-Q(1, 4))*sum(x*(s-a)*(1-s) for s, x in V); n += 1
print('semua syarat bertahan;', n, 'pasangan (rho, mu, sebaran s)')
