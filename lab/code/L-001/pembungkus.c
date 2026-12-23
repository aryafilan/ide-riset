/* Pembungkus sertifikat_pasangan.c untuk dipanggil dari Python (pembanding_lokal.py).
 * Kompilasi: gcc -O2 -shared -fPIC -Dmain=main_asli -o sp.so pembungkus.c -lm */
#include "sertifikat_pasangan.c"
#undef main
static double L_[N],H_[N]; double wv_salin[N];
int putus(int nn,const double*a,const double*b,const double*l,const double*h){n=nn;VT=5e-4;for(int j=0;j<n;j++){xk[j]=a[j];xi[j]=b[j];L_[j]=l[j];H_[j]=h[j];}nodes=0;int r=solve(L_,H_,0,1,0);memcpy(wv_salin,wv,sizeof wv);return r;}
int sampel(int K){return mc(L_,H_,K);}
#ifdef SKALA
void skala(int nn,const double*s){for(int j=0;j<nn;j++)sk[j]=s[j];}
#endif
long simpul(void){return nodes;}
