/* L-002 (sesi penguji): rasio kompetitif deterministik minimaks EKSAK untuk memastikan k-klaster,
   dengan L nilai berbeda di dalam setiap sel antar-ujung selang.
   Uji pasti: s_u < t_l (ketat; seri dipecah dengan indeks sisi), dengan s_u = bobot ke-(n-k) pohon merentang minimum untuk batas atas dan
   t_l = bobot ke-(n-k+1) untuk batas bawah (Lema P1).
   Mode: acak  benih detik nmaks U L D sederhana(0/1) bmaks(0 = bebas; hanya kasus beta_k<=bmaks)    -> cari rasio terbesar terhadap beta_k+1
         lawan b L                       -> contoh penyangkal: b sisi (0,2) dan satu sisi (1,3), k=2
   gcc -O2 -o minimaks_halus minimaks_halus.c */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
#define MS 45000000
int ADD,bk; /* variabel lingkungan ADD=1: nilai permainan = kueri - beta_k*OPT; ADD=2: kueri - OPT - beta_k*min(OPT,n-k) (Teorema 8, harus <= 0) */
int n,m,k,U,L,ea[24],eb[24],lo[24],hi[24],unc[12]; /* lo,hi dalam satuan sel*(L+1) */
static float fv[MS]; static unsigned char ct[MS],mc[MS],mo[MS];
int par[10]; static int fnd(int x){while(par[x]!=x)x=par[x];return x;}
int kr(int*w,int need){ /* bobot MST ke-need */
  int o[24],c=0; for(int i=0;i<m;i++){int j=i;while(j&&w[o[j-1]]>w[i]){o[j]=o[j-1];j--;}o[j]=i;}
  for(int i=0;i<n;i++)par[i]=i;
  for(int i=0;i<m;i++){int a=fnd(ea[o[i]]),b=fnd(eb[o[i]]);if(a!=b){par[a]=b;if(++c==need)return w[o[i]];}}
  return 1<<20;}
int ndist(int*lab){int s=0;for(int i=0;i<n;i++)s|=1<<lab[i];return __builtin_popcount(s);}
/* kembalikan rasio; radix[i]=banyak nilai+1, digit 0 = belum dikueri */
double ratio(void){
  int nv[12],val[12][64],st[13]; st[0]=1;
  for(int i=0;i<U;i++){int e=unc[i];nv[i]=0;for(int v=lo[e]+1;v<hi[e];v++)if(v%(L+1))val[i][nv[i]++]=v;st[i+1]=st[i]*(nv[i]+1);}
  int S=st[U]; if(S>MS)return -1;
  int wl[24],wu[24];
  for(int s=0;s<S;s++){
    for(int e=0;e<m;e++){int f=lo[e]==hi[e];wl[e]=lo[e]*64+(f?e:30);wu[e]=hi[e]*64+(f?e:-30);}int q=0;
    for(int i=0;i<U;i++){int d=s/st[i]%(nv[i]+1);if(d){q++;wl[unc[i]]=wu[unc[i]]=val[i][d-1]*64+unc[i];}}
    ct[s]=kr(wu,n-k)<kr(wl,n-k+1);
    int b=ct[s]?q:99; for(int i=0;i<U;i++){int d=s/st[i]%(nv[i]+1);if(d&&mc[s-d*st[i]]<b)b=mc[s-d*st[i]];}
    mc[s]=b;}
  if(ct[0])return ADD?0:1;
  for(int s=S-1;s>=0;s--){int i,q=0,fr=-1;for(i=0;i<U;i++){if(s/st[i]%(nv[i]+1))q++;else fr=i;}
    if(fr<0)mo[s]=mc[s];else{int b=99;for(int d=1;d<=nv[fr];d++)if(mo[s+d*st[fr]]<b)b=mo[s+d*st[fr]];mo[s]=b;}
    if(ct[s]){fv[s]=ADD?ADD==2?q-(float)mo[s]-(float)bk*(mo[s]<n-k?mo[s]:n-k):q-(float)bk*mo[s]:(float)q/mo[s];continue;}
    float best=1e9;for(i=0;i<U;i++)if(!(s/st[i]%(nv[i]+1))){float w=-1e9;for(int d=1;d<=nv[i];d++)if(fv[s+d*st[i]]>w)w=fv[s+d*st[i]];if(w<best)best=w;}
    fv[s]=best;}
  return fv[0];}
/* beta_k: partisi menjadi k+1 bagian terhubung, sisi terbanyak di antara dua bagian */
int lab[10]; void rec(int i,int mx){
  if(i==n){if(mx!=k+1)return;for(int j=0;j<n;j++)par[j]=j;int c=n;
    for(int e=0;e<m;e++)if(lab[ea[e]]==lab[eb[e]]){int a=fnd(ea[e]),b=fnd(eb[e]);if(a!=b){par[a]=b;c--;}}
    if(c!=k+1)return;int M[10][10]={{0}};for(int e=0;e<m;e++){int a=lab[ea[e]],b=lab[eb[e]];if(a>b){int t=a;a=b;b=t;}if(a!=b&&++M[a][b]>bk)bk=M[a][b];}return;}
  for(int c=0;c<=mx&&c<=k;c++){lab[i]=c;rec(i+1,c==mx?mx+1:mx);}}
void show(double r){printf("rasio %.4f beta_k %d n %d k %d L %d :",r,bk,n,k,L);for(int e=0;e<m;e++)printf(" %d%d(%g,%g)",ea[e],eb[e],lo[e]/(L+1.),hi[e]/(L+1.));puts("");fflush(stdout);}
int main(int c,char**v){ADD=getenv("ADD")?atoi(getenv("ADD")):0;
  if(!strcmp(v[1],"lawan")){int b=atoi(v[2]);L=atoi(v[3]);n=3;k=2;m=U=b+1;for(int i=0;i<m;i++){unc[i]=i;ea[i]=i<b?0:1;eb[i]=i<b?1:2;lo[i]=i<b?0:L+1;hi[i]=lo[i]+2*(L+1);}
    bk=0;rec(0,0);show(ratio());return 0;}
  if(!strcmp(v[1],"satu")){ /* satu n k L m, lalu m kali: a b l u ; sisi tak pasti lebih dulu */
    n=atoi(v[2]);k=atoi(v[3]);L=atoi(v[4]);m=atoi(v[5]);U=0;for(int e=0;e<m;e++){int*q[4]={ea,eb,lo,hi};for(int j=0;j<4;j++)q[j][e]=atoi(v[6+4*e+j]);if(lo[e]<hi[e])unc[U++]=e;lo[e]*=L+1;hi[e]*=L+1;}
    bk=0;rec(0,0);show(ratio());return 0;}
  srand(atoi(v[2]));double T=atof(v[3]);int N=atoi(v[4]);U=atoi(v[5]);L=atoi(v[6]);int D=atoi(v[7]),simple=c>8&&atoi(v[8]),BM=c>9?atoi(v[9]):0;time_t t0=time(0);long cnt=0,viol=0,nt=0;double best[12]={0};
  while(time(0)-t0<T){
    n=3+rand()%(N-2);m=U+rand()%4;if(m<n-1)continue;int ok=1;
    for(int e=0;e<m;e++){do{ea[e]=rand()%n;eb[e]=rand()%n;}while(ea[e]==eb[e]);if(simple)for(int g=0;g<e;g++)if((ea[g]==ea[e]&&eb[g]==eb[e])||(ea[g]==eb[e]&&eb[g]==ea[e]))ok=0;}
    if(!ok)continue;for(int i=0;i<n;i++)par[i]=i;int cc=n;for(int e=0;e<m;e++){int a=fnd(ea[e]),b=fnd(eb[e]);if(a!=b){par[a]=b;cc--;}}if(cc>1)continue;
    for(int e=0;e<m;e++){int a,b;if(e<U){unc[e]=e;do{a=rand()%(D+1);b=rand()%(D+1);}while(a>=b);}else a=b=rand()%(D+1);lo[e]=a*(L+1);hi[e]=b*(L+1);}
    for(k=2;k<n;k++){bk=0;rec(0,0);if(BM&&bk>BM)continue;double r=ratio();if(r<0)continue;cnt++;nt+=ADD?r!=0:r>1;if(ADD?r<=0:r<=1.99)continue;
      if(r>best[bk]+1e-6){best[bk]=r;show(r);} if(ADD==2){viol++;}if(!ADD&&r>bk+1+1e-6){viol++;if(viol<4){printf("LEBIH DARI beta_k+1: ");show(r);}}}
  }
  printf("kasus %ld (tak trivial %ld) pelanggaran %ld maks per beta_k:",cnt,nt,viol);for(int i=1;i<12;i++)if(best[i]>0)printf(" %d:%.4f",i,best[i]);puts("");}
