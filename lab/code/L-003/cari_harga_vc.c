// Cari batas bawah harga ketersarangan selimut titik (integral, berbobot).
// Titik k<=8, taraf m<=6; bobot 0..; pendakian acak pada (waktu sisi, bobot).
// harga(w)=min rantai D1<=..<=Dm, Di selimut G_i, max_i w(Di)/tau_i. Dihitung eksak lewat DP himpunan bagian.
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
static unsigned long long s; static double U(){s^=s<<13;s^=s>>7;s^=s<<17;return (s>>11)*0x1p-53;}
int k,m,bip; int t[8][8]; double w[8]; static double W[256],f[256],g[256];
double harga(){int N=1<<k; W[0]=0; for(int S=1;S<N;S++){int b=__builtin_ctz(S);W[S]=W[S&(S-1)]+w[b];}
 for(int S=0;S<N;S++)f[S]=0;
 for(int i=1;i<=m;i++){ int adj[8]={0}; for(int a=0;a<k;a++)for(int b=0;b<k;b++)if(a!=b&&t[a][b]<=i)adj[a]|=1<<b;
  double tau=1e18; static char ok[256];
  for(int S=0;S<N;S++){ok[S]=1;for(int a=0;a<k;a++)if(!(S>>a&1)&&(adj[a]&~S)){ok[S]=0;break;} if(ok[S]&&W[S]<tau)tau=W[S];}
  if(tau<=1e-12) { // taraf tanpa sisi: Di harus kosong/berbobot nol
    continue; }
  // f[S]=min nilai rantai dengan D_{i-1} subset S  (min atas himpunan bagian)
  for(int S=0;S<N;S++){ if(ok[S]){double r=W[S]/tau; g[S]=f[S]>r?f[S]:r;} else g[S]=1e18;}
  for(int b=0;b<k;b++)for(int S=0;S<N;S++)if(S>>b&1){double x=g[S^(1<<b)];if(x<g[S])g[S]=x;}
  memcpy(f,g,sizeof(double)*N);
 } return f[N-1];}
int main(int c,char**v){k=atoi(v[1]);m=atoi(v[2]);s=88172645463325252ULL^(atoll(v[3])*0x9E3779B97F4A7C15ULL);int R=atoi(v[4]);bip=c>5?atoi(v[5]):0;
 double best=0; for(int r=0;r<R;r++){
  for(int a=0;a<k;a++){w[a]=exp(3*U());for(int b=0;b<a;b++){t[a][b]=t[b][a]=1+(int)(U()*(m+1)); if(bip&&((a^b)&1)==0)t[a][b]=t[b][a]=m+1;}}
  double cur=harga(),T=0.03; int IT=30000;
  for(int it=0;it<IT;it++){ T=0.03*pow(1e-4,(double)it/IT); double ow[8];int ot[8][8];memcpy(ow,w,sizeof w);memcpy(ot,t,sizeof t);
   double u=U(); if(u<0.3){int a=U()*k,b=U()*k; if(a==b||(bip&&((a^b)&1)==0))continue; t[a][b]=t[b][a]=1+(int)(U()*(m+1));}
   else {double sc=pow(10,-4*U()); int q=U()<0.5?1:k; for(int j=0;j<q;j++){int a=q==1?(int)(U()*k):j; w[a]*=exp(sc*(2*U()-1));}}
   double h=harga(); if(h>=cur||U()<exp((h-cur)/T))cur=h; else{memcpy(w,ow,sizeof w);memcpy(t,ot,sizeof t);} }
  if(cur>best+1e-6){best=cur;printf("k=%d m=%d bip=%d harga=%.6f w=",k,m,bip,cur);for(int a=0;a<k;a++)printf("%.4f ",w[a]);printf("sisi:");for(int a=0;a<k;a++)for(int b=0;b<a;b++)if(t[a][b]<=m)printf(" %d%d@%d",b,a,t[a][b]);puts("");fflush(stdout);} }
}
