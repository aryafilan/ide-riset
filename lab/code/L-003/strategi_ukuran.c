// Strategi pecahan yang hanya melihat bagian bobot taraf mendatang: x_u = max_{s>=u} phi(nu_s(S)).
// Model taraf malar dengan ukuran nu_s([0,y])=(y/s)^beta; lawan dicari dengan pemrograman dinamis
// (keadaan: bagian saat ini dan maksimum yang sudah dicapai). Fungsi phi simetris, linear sepotong-sepotong.
// Hanya eksperimen heuristik (kisi kasar); bukan bukti. Pakai: ./a.out benih banyak_simpul [x untuk dua uji tetap]
// strategi x_u = max_{s>=u} phi(nu_s(S)), nu_s([0,y])=(y/s)^beta ; DP untuk penyangkal
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#define N 100
static double V[N+1][N+1],W[N+1][N+1],ph[N+1];
int K;double kn[32];
double phi(double y){ // simetris, knots pada [0,.5]
 int fl=0; if(y>.5){y=1-y;fl=1;} double p=y*2*K; int i=(int)p; if(i>=K)i=K-1; double a=p-i; double v=kn[i]*(1-a)+kn[i+1]*a; return fl?1-v:v;}
double worst(double F,double beta){
 double h=1.0/25; double q=pow(1-h,beta);
 for(int i=0;i<=N;i++){ph[i]=phi(i/(double)N);for(int j=0;j<=N;j++)V[i][j]=0;}
 for(int it=0;it<600;it++){double d=0;
  for(int m=0;m<=N;m++)for(int j=0;j<=N;j++){ if(m<j){W[m][j]=-1e9;continue;}
   double y=j/(double)N,b=-1e9;
   for(int s=0;s<=2;s++){double ss=s*.5; double y2=(y-(1-q)*ss)/q; if(y2<-1e-12||y2>1+1e-12)continue; if(y2<0)y2=0;if(y2>1)y2=1;
     double p=y2*N;int a=(int)p;if(a>=N)a=N-1;double r=p-a; int ma=m>a?m:a, mb=m>a+1?m:a+1;
     double v=(1-r)*V[ma][a]+r*V[mb][a+1];
     v=h*(ph[m]-F*ss)+(1-h)*v; if(v>b)b=v;}
   W[m][j]=b;}
  for(int m=0;m<=N;m++)for(int j=0;j<=m;j++){double e=fabs(W[m][j]-V[m][j]);if(e>d)d=e;V[m][j]=W[m][j];}
  if(d<1e-6)break;}
 double b=-1e9;for(int j=0;j<=N;j++)if(V[j][j]>b)b=V[j][j];return b;}
double val(double beta){double lo=1,hi=6;for(int t=0;t<13;t++){double F=(lo+hi)/2;if(worst(F,beta)>2e-3)lo=F;else hi=F;}return hi;}
int main(int c,char**v){ srand48(atoi(v[1]));K=atoi(v[2]);double beta=1;for(int i=0;i<=K;i++)kn[i]=i<K?0:.5;
 if(c>3){beta=1;printf("step %f\n",val(1));for(int i=0;i<=K;i++)kn[i]=.5*i/K;printf("lin %f\n",val(1));return 0;}
 double B=val(beta);printf("start %f\n",B);
 double sg=.2;for(int it=0;it<400;it++){double o[32],ob=beta;for(int i=0;i<=K;i++)o[i]=kn[i];
  beta*=exp(sg*(drand48()-.5));for(int i=1;i<K;i++){kn[i]+=sg*(drand48()-.5)*(drand48()<.5);if(kn[i]<kn[i-1])kn[i]=kn[i-1];if(kn[i]>.5)kn[i]=.5;}
  double t=val(beta);if(t<=B){B=t;sg*=1.1;}else{beta=ob;for(int i=0;i<=K;i++)kn[i]=o[i];sg*=.985;}}
 printf("best %f beta %f :",B,beta);for(int i=0;i<=K;i++)printf(" %.3f",kn[i]);puts("");}
