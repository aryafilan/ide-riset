"""Sertifikat Teorema 19 (TOPSIS tegas, jarak kuadrat, bobot sama, radius rho=1 atau 1/4). a=1/(1+rho).
Kelompok V (K kriteria), B1 dan B2 (masing-masing 10K). t=(tV,t1,t2): p=(1/2,0,4/5), F=(1,1/8,f), R=(0,157/1000,r), G=(1/2,1/20,g);
f,g,r dipilih supaya CC di s* (separuh V di a, separuh di 1, B di 1) sama dengan p, dibulatkan ke 12 angka.
psi_mu(y)=(1-mu)y+mu y^2, mu=2CC-1.  H(s,mu)=sum_i lam_i(sum_j psi(s_j t_ij)-n'(1-mu)/2)-(sama untuk p, lam_p=1), dibagi K.
Dekat (mu*<=mu<=mu*+0.1): lam dari dua persamaan; periksa lam>0, laju B2>0 (aritmetika selang).
Jauh: lam rasional tetap per selang mu; sup_s H cembung dalam mu, jadi cukup kedua ujung (Fraction, eksak)."""
import numpy as np
from fractions import Fraction as Q
from mpmath import iv, mp, mpf, sqrt
from scipy.optimize import linprog
mp.dps = 40; C = 10
ps = lambda mu, y: (1-mu)*y+mu*y*y
def lawan(a, mu, v, u):
    r = ((1+2*C)*(1-mu)/2-(ps(mu, v)+ps(mu, a*v))/2-C*ps(mu, u))/C; r = mpf(r.numerator)/r.denominator; m = mpf(mu.numerator)/mu.denominator
    return Q(int(mp.nint((-(1-m)+sqrt((1-m)**2+4*m*r))/(2*m)*10**12)), 10**12)
def data(a):
    E1 = Q(1, 4)*(1+a)+8; E2 = Q(1, 8)*(1+a*a)+C*Q(16, 25); x = Q(1+2*C, 2)-E1; mu = x/(x+E2)
    T = [(Q(1, 2), Q(0), Q(4, 5))]+[(v, u, lawan(a, mu, v, u)) for v, u in ((Q(1), Q(1, 8)), (Q(0), Q(157, 1000)), (Q(1, 2), Q(1, 20)))]
    A = [1+2*C+t[0]**2*(1+a*a)-t[0]*(1+a)+2*C*(t[1]**2-t[1]+t[2]**2-t[2]) for t in T]
    return mu, T, A
def supH(a, mu, T, lam):                                   # eksak: maksimum fungsi kuadrat pada [a,1] per kelompok
    L = [-1]+lam; tot = -sum(L)*Q(1+2*C, 2)*(1-mu)
    for g, w in ((0, 1), (1, C), (2, C)):
        b = (1-mu)*sum(l*t[g] for l, t in zip(L, T)); q = mu*sum(l*t[g]**2 for l, t in zip(L, T)); c = [a, Q(1)]
        if q < 0 and a < -b/(2*q) < 1: c.append(-b/(2*q))
        tot += w*max(b*s+q*s*s for s in c)
    return tot
def lp(a, mu, T):
    a, mu = float(a), float(mu); t = np.array(T, float); sg = np.array([-1, 1, 1, 1.]); ub = []
    for g in range(3):
        for s in np.linspace(a, 1, 41):
            e = np.zeros(3); e[g] = -1; ub.append(np.r_[sg*ps(mu, s*t[:, g]), e])
    r = linprog(np.r_[-sg*(1+2*C)*(1-mu)/2, 1, C, C], A_ub=ub, b_ub=np.zeros(len(ub)), bounds=[(1, 1)]+[(0, None)]*3+[(None, None)]*3, method='highs')
    return [Q(round(x*10**6), 10**6) for x in r.x[1:4]]
def dekat(a, mu0, T, A, N=200):
    J = lambda q: iv.mpf(q.numerator)/q.denominator; ai = J(a); m = iv.inf
    t = [[J(x) for x in z] for z in T]; AA = [J(x) for x in A]; kecil = [mpf(9)]*4
    for i in range(N):
        lo, hi = mu0+Q(i, 10*N), mu0+Q(i+1, 10*N); mu = iv.mpf([J(lo).a, J(hi).b]); tau = t[0][0]
        lF = ((1-mu)*tau+(1+ai)*mu*tau**2)/((1-mu)+(1+ai)*mu); lR = (AA[0]-lF*AA[1])/AA[2]
        S1 = lF*t[1][2]+lR*t[2][2]-t[0][2]; S2 = lF*t[1][2]**2+lR*t[2][2]**2-t[0][2]**2
        for j, v in enumerate((lF-tau**2, lR, (1-mu)*S1+mu*(1+ai)*S2, (1-mu)*S1+2*mu*S2)): kecil[j] = min(kecil[j], mpf(v.a))
    return [float(x) for x in kecil]
def jauh(a, mu0, T):
    lo = mu0+Q(1, 10); n = 0; buruk = Q(-9)
    while lo < 1:
        h = Q(1, 20)
        while True:                                        # perkecil selang sampai kedua ujung negatif
            hi = min(Q(1), lo+h); lam = lp(a, (lo+hi)/2, T); v = max(supH(a, lo, T, lam), supH(a, hi, T, lam))
            if v < 0: break
            h /= 2
            if h < Q(1, 10**5): return None, float(lo)
        buruk = max(buruk, v); lo = hi; n += 1
    return n, float(buruk)
if __name__ == '__main__':
    for rho in (Q(1), Q(1, 4)):
        a = 1/(1+rho); mu, T, A = data(a)
        print(f'rho={rho} mu*={float(mu):.6f} t2 (p,F,R,G)={[round(float(t[2]),6) for t in T]} A/K={[round(float(x),4) for x in A]}')
        print('   dekat: batas bawah selang (lam_F-1/4, lam_R, laju B2 di a, laju B2 di 1) =', [round(x, 5) for x in dekat(a, mu, T, A)])
        print('   jauh : (banyak selang, sup H/K terbesar) =', jauh(a, mu, T))
