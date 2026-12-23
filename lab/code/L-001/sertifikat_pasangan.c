/* Sertifikat ketahanan pasangan pada TOPSIS baku, W={l<=w<=h, sum w=1}.
 * Hasil: LANGGAR (ada w dengan C_k>C_i, diperiksa langsung) atau
 *        SERTIFIKAT (C_k<=C_i+EPS untuk semua w), lewat cabang-dan-batas
 *        dengan batas dual (y,lambda) yang sah untuk pengali apa pun.
 * Pembanding: 100.000 sampel hit-and-run. Penggunaan: ./s banyak_pasangan rentang [ambang]. Kompilasi: gcc -O2 -o s sertifikat_pasangan.c -lm */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#define N 41
#ifndef EPS
#define EPS 1e-3
#endif
#define TOL 1e-13
#ifndef NODEMAX
#define NODEMAX 200000
#endif
/* -DSKALA: tiap kriteria berskala sk[j] (normalisasi vektor: (maks-min)/norma kolom, <=1) */
#ifdef SKALA
static double sk[N];
#define Q(j) (sk[j]*sk[j])
#else
#define Q(j) 1.0
#endif
static int n; static double xk[N],xi[N]; static long nodes; static double wv[N];
static double U(){return (rand()+0.5)/((double)RAND_MAX+1);}
static double C(const double*x,const double*w){double a=0,b=0;for(int j=0;j<n;j++){a+=Q(j)*w[j]*w[j]*x[j]*x[j];b+=Q(j)*w[j]*w[j]*(1-x[j])*(1-x[j]);}a=sqrt(a);b=sqrt(b);return a/(a+b);}
static double VT=1e-12; /* ambang pelanggaran; argumen ketiga, harus < EPS */
static int viol(const double*w){return C(xk,w)>C(xi,w)+VT;}
/* D(lambda) untuk koefisien c; w pencapainya */
static double D(const double*c,const double*l,const double*h,double lam,double*w){double s=lam;for(int j=0;j<n;j++){double v,b;
  if(c[j]>0){double p=c[j]*(l[j]+h[j]),q=-c[j]*l[j]*h[j];b=(p-lam>0)?h[j]:l[j];v=(p-lam)*b+q;}
  else{b=c[j]<0?lam/(2*c[j]):(lam<0?h[j]:l[j]);if(b<l[j])b=l[j];if(b>h[j])b=h[j];v=c[j]*b*b-lam*b;}
  w[j]=b;s+=v;}return s;}
static double minlam(const double*c,const double*l,const double*h,double*w){double a=-4,b=4;for(int t=0;t<45;t++){double m=(a+b)/2,s=0;D(c,l,h,m,w);for(int j=0;j<n;j++)s+=w[j];if(s>1)a=m;else b=m;}
  double w1[N],d1=D(c,l,h,a,w1),d2=D(c,l,h,b,w);
  /* campuran dua pencapai agar jumlahnya 1 */
  double s1=0,s2=0;for(int j=0;j<n;j++){s1+=w1[j];s2+=w[j];}double t=(s1-s2>1e-15)?(1-s2)/(s1-s2):0;if(t<0)t=0;if(t>1)t=1;for(int j=0;j<n;j++)w[j]+=t*(w1[j]-w[j]);
  return d1<d2?d1:d2;}
static double al[N],be[N];
static void coef(double y,double*c){for(int j=0;j<n;j++)c[j]=y*al[j]+(1-y)*be[j];}
/* 1=langgar, 0=sertifikat, -1=batas simpul */
static int solve(const double*l0,const double*h0,double t1,double t2,int dep){
  double l[N],h[N],c[N],w[N];memcpy(l,l0,sizeof l);memcpy(h,h0,sizeof h);
  if(++nodes>NODEMAX)return -1;
  double sl=0,sh=0;for(int j=0;j<n;j++){sl+=l[j];sh+=h[j];}if(sl>1+1e-15||sh<1-1e-15)return 0;
  for(int j=0;j<n;j++){double a=1-(sh-h[j]),b=1-(sl-l[j]);if(a>l[j])l[j]=a;if(b<h[j])h[j]=b;if(h[j]<l[j])h[j]=l[j];}
  double T1=t1+EPS;if(T1>1)return 0;
  for(int j=0;j<n;j++){al[j]=Q(j)*((1-T1)*(1-T1)*xk[j]*xk[j]-T1*T1*(1-xk[j])*(1-xk[j]));be[j]=Q(j)*(t2*t2*(1-xi[j])*(1-xi[j])-(1-t2)*(1-t2)*xi[j]*xi[j]);}
  double a=0,b=1,best=1e9,bc[N]={0},bw[N]={0};const double g=0.6180339887498949;double y1=b-g*(b-a),y2=a+g*(b-a),f1,f2;
  #define EV(y,f) coef(y,c);f=minlam(c,l,h,w);if(viol(w)){double s=0;for(int j=0;j<n;j++)s+=w[j];if(fabs(s-1)<1e-9){memcpy(wv,w,sizeof w);return 1;}}if(f<best){best=f;memcpy(bc,c,sizeof c);memcpy(bw,w,sizeof w);}if(best<-TOL)return 0;
  EV(0.0,f1) EV(1.0,f1) EV(y1,f1) EV(y2,f2)
  for(int t=0;t<18;t++){if(f1<f2){b=y2;y2=y1;f2=f1;y1=b-g*(b-a);EV(y1,f1)}else{a=y1;y1=y2;f1=f2;y2=a+g*(b-a);EV(y2,f2)}}
  /* cabang: celah tali busur terbesar atau lebar tau */
  int J=-1;double mg=0,w2=0;for(int j=0;j<n;j++){w2+=bw[j]*bw[j];if(h[j]-l[j]>1e-9){double q=(fabs(al[j])+fabs(be[j]))*(h[j]-l[j])*(h[j]-l[j])/4;if(bc[j]<=0)q*=0.1;if(q>mg){mg=q;J=j;}}}
  if(J<0||(t2-t1)*w2*0.5>mg){double m=(t1+t2)/2;if(t2-t1<1e-9)return -1;int r=solve(l,h,t1,m,dep+1);if(r)return r;return solve(l,h,m,t2,dep+1);}
  double m=(l[J]+h[J])/2,s=h[J];h[J]=m;int r=solve(l,h,t1,t2,dep+1);if(r)return r;h[J]=s;l[J]=m;return solve(l,h,t1,t2,dep+1);}
static int mc(const double*l,const double*h,int K){double w[N],sl=0,sh=0;for(int j=0;j<n;j++){sl+=l[j];sh+=h[j];}for(int j=0;j<n;j++)w[j]=l[j]+(1-sl)/(sh-sl)*(h[j]-l[j]);
  for(int t=0;t<K+500;t++){int p=rand()%n,q=rand()%(n-1);if(q>=p)q++;double lo=fmax(l[p]-w[p],w[q]-h[q]),hi=fmin(h[p]-w[p],w[q]-l[q]);double d=lo+U()*(hi-lo);w[p]+=d;w[q]-=d;if(t>=500&&C(xk,w)>C(xi,w))return 1;}return 0;}
int main(int c_,char**v){int R=atoi(v[1]);double r=atof(v[2]);if(c_>3)VT=atof(v[3]);srand(7);printf("rentang bobot (1+-%.2f)/n, %d pasangan per baris, eps=%g\n n langgar sertif batas | MC-lolos-tapi-langgar | akar%% median maks simpul\n",r,R,EPS);
  int ns[]={3,4,5,6,8,10,20,40};long*nd=malloc(R*sizeof(long));
  for(int z=0;z<8;z++){n=ns[z];int V=0,S=0,L=0,M=0,root=0,bad=0;
    for(int t=0;t<R;t++){double l[N],h[N],w[N];for(int j=0;j<n;j++){l[j]=fmax(0,(1-r)/n);h[j]=(1+r)/n;}
      do{for(int j=0;j<n;j++){xk[j]=U();xi[j]=U();w[j]=1.0/n;}}while(C(xk,w)>=C(xi,w));
      nodes=0;int res=solve(l,h,0,1,0);nd[t]=nodes;if(nodes==1)root++;int m=mc(l,h,100000);
      if(res==1){double q=0;for(int j=0;j<n;j++){q+=wv[j];if(wv[j]<l[j]-1e-9||wv[j]>h[j]+1e-9)abort();}if(fabs(q-1)>1e-8||!viol(wv))abort();V++;if(!m)M++;}else if(res==0){S++;if(m){/* boleh bila selisih<eps */bad++;}}else L++;}
    for(int a=1;a<R;a++){long k=nd[a];int b=a;while(b&&nd[b-1]>k){nd[b]=nd[b-1];b--;}nd[b]=k;}
    printf("%2d %6d %6d %4d | %4d | %5.1f %5ld %7ld | sertif dgn pelanggaran<eps menurut MC: %d\n",n,V,S,L,M,100.0*root/R,nd[R/2],nd[R-1],bad);fflush(stdout);}
}
