// Mencari penyangkal Dugaan Q.3 (L-002) pada graf ganda dengan pencarian mendaki.
// Instance: C = hutan elemen awal (l paling kecil), elemen luar C datang menurut urutan o,
// batas atas semua melebihi semua batas bawah; urutan u: C dahulu, lalu elemen luar 'ea'.
// Skor = banyak (P,H) sehingga (P\H)+f mengenai semua sertifikat untuk suatu f. Skor 0 -> periksa semua W berukuran beta+1.
// Perbaikan 2026-12-25 14.32: anggota C tidak dihitung sebagai anggota W, sebab model l=-tak hingga
// hanya sah bila W cap C kosong. Versi sebelumnya membolehkan f di C sehingga terlalu longgar.
// Pakai: ./lawan_himpunan_saksi benih detik n m k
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
 long lengkap(){long c=0;U F=(1u<<m)-1;int s=min(be+1,m);for(U W=(1u<<s)-1;W<=F;){c+=kena(W);U a=W&-W,q=W+a;W=(((q^W)>>2)/a)|q;}return c;}
};
int main(int c,char**v){g.seed(atoi(v[1]));double lim=atof(v[2]);n=atoi(v[3]);m=atoi(v[4]);k=atoi(v[5]);
 vector<int>L(n);function<void(int,int)>rec=[&](int i,int q){if(i==n){if(q==k)P1.push_back(L);if(q==k+1)P2.push_back(L);return;}for(int j=0;j<=q&&j<=k;j++){L[i]=j;rec(i+1,max(q,j+1));}};rec(0,0);
 auto t0=chrono::steady_clock::now();auto T=[&]{return chrono::duration<double>(chrono::steady_clock::now()-t0).count();};
 long ev=0,nol=0,pat=0;int gl=1e9;map<int,long>h;
 while(T()<lim){I x;for(int i=0;i<m;i++){int a=R(n),b=R(n-1);if(b>=a)b++;x.E.push_back({a,b});x.o.push_back(i);}shuffle(x.o.begin(),x.o.end(),g);x.ea=R(m);
  Ev z(x);double cur=z.ok?z.skor():1e6;
  for(int it=0;it<1500&&T()<lim;it++){I y=x;int q=1+R(2);while(q--){int w=R(5);if(w<2){int i=R(m),a=R(n),b=R(n-1);if(b>=a)b++;if(R(2))y.E[i]=y.E[R(m)];else y.E[i]={a,b};}else if(w<4){int i=R(m),j=R(m);int z=y.o[i];y.o.erase(y.o.begin()+i);y.o.insert(y.o.begin()+j,z);}else y.ea=R(m);}
   Ev e(y);if(!e.ok)continue;int s=e.skor();ev++;h[min(s,6)]++;
   if(s<=cur||exp((cur-s)/0.4)>R(1000000)/1e6){x=y;cur=s;}
   bool pr=s<gl;gl=min(gl,s);
   if(s==0){nol++;long w=nol<=400?e.lengkap():-1;if(w==0)pat++;if((w==0&&pat<=3)||pr){printf("skor0 n%d m%d k%d beta=%d C=%x W_sah(beta+1)=%ld%s sisi",n,m,k,e.be,e.C,w,w==0?" PENYANGKAL":"");for(auto&t:y.E)printf(" %d%d",t[0],t[1]);printf(" urut");for(int t:y.o)printf(" %d",t);printf(" ea %d\n",y.ea);fflush(stdout);}}
  }}
 printf("n%d m%d k%d eval %ld skor0 %ld penyangkal %ld | skor:",n,m,k,ev,nol,pat);for(auto&p:h)printf(" %d:%ld",p.first,p.second);puts("");}
