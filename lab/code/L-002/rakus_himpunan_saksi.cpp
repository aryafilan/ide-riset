// Pencarian mendaki: maksimum |W|-beta untuk konstruksi rakus (graf ganda). ./hc benih detik n m k
#include <bits/stdc++.h>
using namespace std; typedef unsigned U; mt19937 g; int R(int n){return g()%n;}
int n,m,k; vector<vector<int>> parts; // partisi dalam label RGS
vector<vector<int>> P1,P2; vector<vector<int>> ref; // P1: k bagian (flat peringkat n-k), P2: k+1 bagian
bool conn(const vector<int>&lab,int K,const vector<array<int,2>>&E,U S){int p[10];for(int i=0;i<n;i++)p[i]=i;int c=n;auto f=[&](int x){while(p[x]!=x)x=p[x]=p[p[x]];return x;};for(int i=0;i<m;i++)if(S>>i&1){int a=E[i][0],b=E[i][1];if(lab[a]!=lab[b])continue;a=f(a);b=f(b);if(a!=b)p[a]=b,c--;}return c==K;}
struct I{vector<array<int,2>>E;int nc;vector<int>o;}; // C dibentuk dari hutan: elemen 0..n-k-2 pertama yang bebas
bool best_ok;
int eval(const I&x,U*Wo,int*bo,bool&dal){ // C = partisi dari elemen awal urutan o hingga peringkat r-1
 int r=n-k;U F=(1u<<m)-1;int p[10];for(int i=0;i<n;i++)p[i]=i;auto f=[&](int a){while(p[a]!=a)a=p[a];return a;};int rk=0;for(int e:x.o){if(rk==r-1)break;int a=f(x.E[e][0]),b=f(x.E[e][1]);if(a!=b)p[a]=b,rk++;}
 if(rk<r-1)return -99;U C=0;for(int i=0;i<m;i++)if(f(x.E[i][0])==f(x.E[i][1]))C|=1u<<i;
 vector<int>a1;for(size_t i=0;i<P1.size();i++)if(conn(P1[i],k,x.E,F))a1.push_back(i);
 int be=0;for(auto&L:P2)if(conn(L,k+1,x.E,F)){int cnt[10][10]={};for(auto&e:x.E){int a=L[e[0]],b=L[e[1]];if(a!=b){if(a>b)swap(a,b);be=max(be,++cnt[a][b]);}}}
 vector<U>fl;for(int i:a1){U s=0;for(int e=0;e<m;e++)if(P1[i][x.E[e][0]]==P1[i][x.E[e][1]])s|=1u<<e;fl.push_back(s);}
 U W=0,A=C;for(int e:x.o){if(C>>e&1)continue;A|=1u<<e;for(size_t q=0;q<a1.size();q++)if(!(W&~fl[q])&&conn(P1[a1[q]],k,x.E,A&~W)){W|=1u<<e;break;}}
 // W dalam satu cl(C+x)?
 int rr=rk;for(int e=0;e<m;e++)if(W>>e&1){int a=f(x.E[e][0]),b=f(x.E[e][1]);if(a!=b)p[a]=b,rr++;}dal=rr<=r;
 *Wo=W;*bo=be;return __builtin_popcount(W)+(dal?1:0)-be;}
int main(int c,char**v){g.seed(atoi(v[1]));double lim=atof(v[2]);n=atoi(v[3]);m=atoi(v[4]);k=atoi(v[5]);
 vector<int>L(n);function<void(int,int)>rec=[&](int i,int q){if(i==n){if(q==k)P1.push_back(L);if(q==k+1)P2.push_back(L);return;}for(int j=0;j<=q&&j<=k;j++){L[i]=j;rec(i+1,max(q,j+1));}};rec(0,0);
 auto t0=chrono::steady_clock::now();map<int,long>H;int gl=-99;long ev=0;
 while(chrono::duration<double>(chrono::steady_clock::now()-t0).count()<lim){I x;for(int i=0;i<m;i++){int a=R(n),b=R(n-1);if(b>=a)b++;x.E.push_back({a,b});x.o.push_back(i);}shuffle(x.o.begin(),x.o.end(),g);U W;int be;bool d;double cur=eval(x,&W,&be,d)+0.0;
  for(int it=0;it<3000;it++){I y=x;int q=1+R(2);while(q--){if(R(2)){int i=R(m),a=R(n),b=R(n-1);if(b>=a)b++;if(R(2)){y.E[i]=y.E[R(m)];}else y.E[i]={a,b};}else{int i=R(m),j=R(m);int z=y.o[i];y.o.erase(y.o.begin()+i);y.o.insert(y.o.begin()+j,z);}}
   int s=eval(y,&W,&be,d);ev++;H[s]++;double sc=s+0.05*__builtin_popcount(W)+(d?0:0.3);if(sc>=cur||exp((sc-cur)/0.15)>R(1000000)/1e6){x=y;cur=sc;}
   if(s>gl){gl=s;printf("n%d m%d k%d maks |W|+[f]-beta=%d beta=%d W=%x C.. sisi",n,m,k,s,be,W);for(auto&e:y.E)printf(" %d%d",e[0],e[1]);printf(" urut");for(int e:y.o)printf(" %d",e);puts("");fflush(stdout);}}}
 printf("n%d m%d k%d eval %ld",n,m,k,ev);for(auto&p:H)printf(" %d:%ld",p.first,p.second);puts("");}
