"""L-005, telaah batas alpha: ulang batas bawah alpha >= 0.5429 dengan aritmetika selang.
0 <= E K(g-g') = K(0)+2 int_0^1 K'(u)T(u)du, K(u)=sum w cos(t u), w>=0. Bila alpha < c maka ruas kanan <= F(c).
F(c) dibatasi dari atas pada kisi titik tengah: sin dihitung dengan aritmetika selang mpmath (iv),
galat kuadratur <= 2 (W1+W2)/(4n). F(0.5429) < 0 membuktikan alpha >= 0.5429.
"""
import sys
from mpmath import iv, mpf
iv.prec = 60
FREK = [("4.75", ".1889"), ("10", ".0488"), ("16.7", ".014"), ("23.1", ".0025"), ("30", ".0021")]
def F(c, n):
    c = iv.mpf(c); fr = [(iv.mpf(t), iv.mpf(w)) for t, w in FREK]; tot = iv.mpf(0); nol = iv.mpf(0)
    for i in range(n):
        u = iv.mpf(2*i+1)/(2*n); d = nol
        for t, w in fr: d -= w*t*iv.sin(t*u)
        atas = c*(1-u); b = 1-c*(1+u); bwh = iv.mpf([max(mpf(0), b.a), max(mpf(0), b.b)])
        v = []                                  # nilai atas pada kedua kemungkinan tanda d
        if d.b > 0: v.append((iv.mpf(d.b)*atas).b)
        if d.a <= 0: v.append((iv.mpf(min(d.b, mpf(0)))*bwh).b)
        tot += iv.mpf(max(v))
    W1 = sum((w*t for t, w in fr), nol); W2 = sum((w*t*t for t, w in fr), nol)
    return (sum((w for _, w in fr), nol)+2*tot/n+2*(W1+W2)/(4*n)).b
if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 200000
    x = F("0.5429", n); print("batas atas F(0.5429) =", x, "-> alpha >= 0.5429 terbukti" if x < 0 else "-> TIDAK terbukti")
