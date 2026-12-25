// Q.3 (L-002), model kuat dengan W cap C kosong: pencarian mendaki, waktu gagal pasangan (P,H), dan iterasi perbaikan.
// Keluaran: pasangan gagal; P' yang semua K-nya lebih cepat gagal (<i) atau sama (=i); keadaan tanpa P\H yang tahan (takada);
// langkah iterasi terpanjang; iterasi yang berputar; banyak skor 0 (tidak ada (P\H)+f yang berhasil).
// Pakai: ./perbaikan_lokal_saksi benih detik n m k
#include <bits/stdc++.h>
using namespace std; typedef unsigned U; mt19937 g; int R(int n){return g()%n;}
int n,m,k; vector<vector<int>> P1,P2;
struct I{vector<array<int,2>>E;vector<int>o;int ea;};
struct Ev{ const I&x;U C=0;int be=0;bool ok=false;vector<U>fl,hy,A;vector<int>co;U hi=0;
 int rk(U S){int p[10];for(int i=0;i<n;i++)p[i]=i;int c=0;for(;S;S&=S-1){int i=__builtin_ctz(S);int a=x.E[i][0],b=x.E[i][1];while(p[a]!=a)a=p[a];while(p[b]!=b)b=p[b];if(a!=b)p[a]=b,c++;}return c;}
 Ev(const I&y):x(y){int r=n-k;U F=(1u<<m)-1;if(rk(F)!=n-1)return;U S=0;for(int e:x.o){if(rk(S)==r-1)break;if(rk(S|1u<<e)>rk(S))S|=1u<<e;}if(rk(S)<r-1)return;
  for(int i=0;i<m;i++)if(rk(S|1u<<i)==r-1)C|=1u<<i;
  auto se=[&](vector<int>&L){U s=0;for(int e=0;e<m;e++)if(L[x.E[e][0]]==L[x.E[e][1]])s|=1u<<e;return s;};
  for(auto&L:P1){U s=se(L);if(rk(s)==r)fl.push_back(s);}for(auto&L:P2){U s=se(L);if(rk(s)==r-1)hy.push_back(s);}
  for(U P:fl)for(U H:hy)if((H&~P)==0)be=max(be,__builtin_popcount(P&~H));
  U a=C;for(int e:x.o)if(!(C>>e&1)){a|=1u<<e;A.push_back(a);}
  int ea=-1;for(int q=0;q<m;q++){int e=(x.ea+q)%m;if(!(C>>e&1)){ea=e;break;}}
  for(U P:fl)if((C&~P)==0&&(P>>ea&1))hi=P;ok=true;}
 bool kena(U W){int r=n-k;W&=~C;if((W&~hi)==0)return false;
  for(U P:fl)if((C&~P)==0&&(W&~P)==0&&rk((P&~W)|C)==r)return false; // M=C
  for(int i=A.size()-1;i>=0;i--)for(U P:fl)if((W&A[i]&~P)==0&&rk(P&A[i]&~W)==r)return false;return true;}
 int skor(){int s=0;for(U P:fl)for(U H:hy)if((H&~P)==0){U B=P&~H;bool q=kena(B);for(int f=0;f<m&&!q;f++)if(!(P>>f&1)&&!(C>>f&1))q=kena(B|1u<<f);s+=q;}return s;}
 int waktu(U W){int r=n-k;W&=~C;for(int i=0;i<(int)A.size();i++)for(U P:fl)if((W&A[i]&~P)==0&&rk(P&A[i]&~W)==r)return i;return A.size();}
 // z: [0] pasangan gagal; [1] semua K pada suatu P' gagal lebih cepat (<i); [2] terbaik = i; [3] tidak ada pasangan tahan; [4] iterasi dari (P1,C) langkah maks; [5] iterasi berputar
 void lokal(long*z){int r=n-k;vector<int>pos(m);{int q=0;for(int i=0;i<m;i++)if(C>>i&1)pos[i]=q++;for(int e:x.o)if(!(C>>e&1))pos[e]=q++;}
  auto key=[&](U B){U k=0;for(int i=0;i<m;i++)if(B>>i&1)k|=1u<<(m-1-pos[i]);return k;};
  map<U,array<U,3>>bt;int mx=0;map<U,int>tw;for(U P:fl)for(U H:hy)if((H&~P)==0&&((P&C)&~H)==0){U B=P&~H;int t=waktu(B);tw[B]=t;array<U,3>v={(U)t,key(B),B};if(!bt.count(P)||v>bt[P])bt[P]=v;mx=max(mx,t);}
  int N=A.size();if(mx<N){if(z[3]++<3){printf("TAKADA n%d m%d k%d beta=%d mx=%d N=%d C=%x skor=%d W=%ld sisi",n,m,k,be,mx,N,C,skor(),lengkap());for(auto&t:x.E)printf(" %d%d",t[0],t[1]);printf(" urut");for(int t:x.o)printf(" %d",t);printf(" ea %d\n",x.ea);fflush(stdout);}}
  auto gg=[&](U W,int i){vector<U>g;for(U Q:fl)if((W&A[i]&~Q)==0&&rk(Q&A[i]&~W)==r)g.push_back(Q);return g;};
  for(auto&q:tw){U W=q.first;int i=q.second;if(i==N)continue;z[0]++;for(U Q:gg(W,i)){int t=bt[Q][0];if(t<i)z[1]++;else if(t==i)z[2]++;}}
  // iterasi
  U P1=0;int x1=-1;for(int e:x.o)if(!(C>>e&1)){x1=e;break;}for(U P:fl)if((C&~P)==0&&(P>>x1&1))P1=P;U W=P1&~C;int st=0;while(waktu(W)<N){auto g=gg(W,waktu(W));U nb=0;array<U,3>v={0,0,0};for(U Q:g)v=max(v,bt[Q]);nb=v[2];if(++st>50){z[5]++;break;}W=nb;}if(st<=50)z[4]=max(z[4],(long)st);}
 bool leks(U&bb){vector<int>pos(m);{int q=0;for(int i=0;i<m;i++)if(C>>i&1)pos[i]=q++;for(int e:x.o)if(!(C>>e&1))pos[e]=q++;}U kb=0;bb=0;for(U P:fl)for(U H:hy)if((H&~P)==0&&((P&C)&~H)==0){U B=P&~H,k=0;for(int i=0;i<m;i++)if(B>>i&1)k|=1u<<(m-1-pos[i]);if(k>kb)kb=k,bb=B;}bool q=kena(bb);for(int f=0;f<m&&!q;f++)q=kena(bb|1u<<f);return q;}
 long lengkap(){long c=0;U F=(1u<<m)-1;int s=min(be+1,m);for(U W=(1u<<s)-1;W<=F;){c+=kena(W);U a=W&-W,q=W+a;W=(((q^W)>>2)/a)|q;}return c;}
};
int main(int c,char**v){g.seed(atoi(v[1]));double lim=atof(v[2]);n=atoi(v[3]);m=atoi(v[4]);k=atoi(v[5]);
 vector<int>L(n);function<void(int,int)>rec=[&](int i,int q){if(i==n){if(q==k)P1.push_back(L);if(q==k+1)P2.push_back(L);return;}for(int j=0;j<=q&&j<=k;j++){L[i]=j;rec(i+1,max(q,j+1));}};rec(0,0);
 auto t0=chrono::steady_clock::now();auto T=[&]{return chrono::duration<double>(chrono::steady_clock::now()-t0).count();};
 long z4[6]={0},pc=0,lg=0,ev=0,nol=0,pat=0;int gl=1e9;map<int,long>h;
 while(T()<lim){I x;for(int i=0;i<m;i++){int a=R(n),b=R(n-1);if(b>=a)b++;x.E.push_back({a,b});x.o.push_back(i);}shuffle(x.o.begin(),x.o.end(),g);x.ea=R(m);
  Ev z(x);double cur=z.ok?z.skor():1e6;
  for(int it=0;it<1500&&T()<lim;it++){I y=x;int q=1+R(2);while(q--){int w=R(5);if(w<2){int i=R(m),a=R(n),b=R(n-1);if(b>=a)b++;if(R(2))y.E[i]=y.E[R(m)];else y.E[i]={a,b};}else if(w<4){int i=R(m),j=R(m);int z=y.o[i];y.o.erase(y.o.begin()+i);y.o.insert(y.o.begin()+j,z);}else y.ea=R(m);}
   Ev e(y);if(!e.ok)continue;int s=e.skor();ev++;if(ev%3==0){e.lokal(z4);}h[min(s,6)]++;
   if(s<=cur||exp((cur-s)/0.4)>R(1000000)/1e6){x=y;cur=s;}
   bool pr=s<gl;gl=min(gl,s);
   if(s==0){nol++;long w=nol<=400?e.lengkap():-1;if(w==0)pat++;if((w==0&&pat<=3)||pr){printf("skor0 n%d m%d k%d beta=%d C=%x W_sah(beta+1)=%ld%s sisi",n,m,k,e.be,e.C,w,w==0?" PENYANGKAL":"");for(auto&t:y.E)printf(" %d%d",t[0],t[1]);printf(" urut");for(int t:y.o)printf(" %d",t);printf(" ea %d\n",y.ea);fflush(stdout);}}
  }}
 printf("gagal %ld | <i %ld | =i %ld | takada %ld | langkah %ld | putar %ld; ",z4[0],z4[1],z4[2],z4[3],z4[4],z4[5]);printf("n%d m%d k%d eval %ld skor0 %ld penyangkal %ld | skor:",n,m,k,ev,nol,pat);for(auto&p:h)printf(" %d:%ld",p.first,p.second);puts("");}
