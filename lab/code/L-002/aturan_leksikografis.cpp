// Uji Teorema 12 (L-002): W=(P\H)+f dengan P\H maksimum leksikografis menurut l, H memuat P cap C.
// Kriteria eksak sama dengan himpunan_saksi.cpp; ujung selang generik.
// Pakai: ./aturan_leksikografis jenis benih detik mmaks
#include <bits/stdc++.h>
using namespace std; typedef unsigned U;
mt19937 g; int R(int n){return g()%n;}
int m; vector<int> rk; vector<U> cl;
int main(int c,char**v){int jenis=atoi(v[1]);g.seed(atoi(v[2]));double lim=atof(v[3]);int mm=atoi(v[4]);
 long tot=0,gagal=0,bf_gagal=0,mat=0; map<int,long> perb,ketat; auto t0=chrono::steady_clock::now();
 while(chrono::duration<double>(chrono::steady_clock::now()-t0).count()<lim){
  m=3+R(mm-2); rk.assign(1u<<m,0); string ds;
  int n; vector<vector<int>> col; vector<pair<int,int>> ed;
  if(jenis==0){n=3+R(4); for(int i=0;i<m;i++){int a=R(n),b=R(n-1);if(b>=a)b++;ed.push_back({a,b});ds+=to_string(a)+"-"+to_string(b)+" ";}
   for(U S=0;S<(1u<<m);S++){int p[8];iota(p,p+8,0);function<int(int)>f=[&](int x){return p[x]==x?x:p[x]=f(p[x]);};int k=0;for(int i=0;i<m;i++)if(S>>i&1){int a=f(ed[i].first),b=f(ed[i].second);if(a!=b)p[a]=b,k++;}rk[S]=k;}
  }else{n=2+R(4);for(int i=0;i<m;i++){vector<int>x(n);do for(int&y:x)y=R(3)?R(jenis):0;while(all_of(x.begin(),x.end(),[](int y){return!y;}));col.push_back(x);for(int y:x)ds+=to_string(y);ds+=" ";}
   for(U S=0;S<(1u<<m);S++){vector<vector<int>>B;for(int i=0;i<m;i++)if(S>>i&1){auto x=col[i];for(auto&b:B){int q=0;while(!b[q])q++;int k=x[q];for(int j=0;j<n;j++)x[j]=((x[j]-k*b[j])%jenis+jenis)%jenis;}int q=0;while(q<n&&!x[q])q++;if(q<n){int inv=1;while(inv*x[q]%jenis!=1)inv++;for(int&y:x)y=y*inv%jenis;B.push_back(x);}}rk[S]=B.size();}}
  U F=(1u<<m)-1;int rn=rk[F];if(rn<2)continue;mat++;
  cl.assign(1u<<m,0);for(U S=0;S<=F;S++)for(int i=0;i<m;i++)if(rk[S|1u<<i]==rk[S])cl[S]|=1u<<i;
  for(int rep=0;rep<40;rep++){int r=1+R(rn-1);vector<U>fl,fm;for(U S=0;S<=F;S++)if(cl[S]==S){if(rk[S]==r)fl.push_back(S);if(rk[S]==r-1)fm.push_back(S);}
   int be=0;for(U P:fl)for(U H:fm)if((H&P)==H)be=max(be,__builtin_popcount(P&~H));
   int sz=1+R(12);vector<int>l(m),u(m);for(int i=0;i<m;i++){l[i]=R(sz)*2;u[i]=l[i]+2*R(sz)+(R(4)?1:0);}{vector<array<int,3>>z;for(int i=0;i<m;i++){int j=R(1000);z.push_back({l[i],j,2*i});if(u[i]!=l[i])z.push_back({u[i],R(1000),2*i+1});}sort(z.begin(),z.end());vector<int>L(m,-1),UU(m,-1);for(int q=0;q<(int)z.size();q++){int i=z[q][2]/2;if(z[q][2]&1)UU[i]=q;else L[i]=q;}for(int i=0;i<m;i++){if(UU[i]<0)UU[i]=L[i];}l=L;u=UU;}
   // ambang tau: M={u<tau},A={l<tau}; ujung terbuka: titik tau setengah + tepat di ujung
   set<int>T;for(int i=0;i<m;i++)T.insert({4*l[i]+1,4*l[i]-1,4*u[i]-1,4*u[i]+1});
   // selang [l,u] disempitkan (4l+... ) : l'=4l, u'=4u (sudah berbeda dari tau ganjil)
   vector<pair<U,U>>MA;bool pasti=false;for(int t:T){U M=0,A=0;for(int i=0;i<m;i++){if(4*u[i]<t)M|=1u<<i;if(4*l[i]<t)A|=1u<<i;}
     if(rk[M]>=r&&rk[A]<=r)pasti=true; if(rk[M]<=r&&rk[A]>=r)MA.push_back({M,A});}
   if(pasti)continue; sort(MA.begin(),MA.end());MA.erase(unique(MA.begin(),MA.end()),MA.end());
   auto kena=[&](U W){for(auto&q:MA){U M=q.first,A=q.second;for(U P:fl)if((M&~P)==0&&((W&A)&~P)==0&&rk[P&A&~(W&~M)]==r)return false;}return true;};
   tot++;
   U PA=0,C=0; {U A=0;vector<int>o(m);iota(o.begin(),o.end(),0);sort(o.begin(),o.end(),[&](int x,int y){return l[x]<l[y];});for(int i:o){if(rk[A|1u<<i]>r)break;A|=1u<<i;}PA=cl[A];
     U M=0;sort(o.begin(),o.end(),[&](int x,int y){return u[x]<u[y];});for(int i:o){if(rk[M|1u<<i]>r-1)break;M|=1u<<i;}C=cl[M];}
   auto adaf=[&](U B){for(int f=0;f<m;f++)if(kena(B|1u<<f))return true;return false;};



   {vector<int>ol(m);iota(ol.begin(),ol.end(),0);sort(ol.begin(),ol.end(),[&](int x,int y){return l[x]<l[y];});
    auto key=[&](U B){U k=0;for(int q=0;q<m;q++)if(B>>ol[q]&1)k|=1u<<(m-1-q);return k;};
    U bb=0,kb=0;for(U P:fl)for(U H:fm)if((H&P)==H&&((P&C)&~H)==0){U B=P&~H;if(key(B)>kb)kb=key(B),bb=B;}
    // modular: setiap pasangan flat di dalam tiap flat berperingkat r
    bool mod=true;vector<U>fa;for(U X=0;X<=F;X++)if(cl[X]==X&&rk[X]<=r)fa.push_back(X);
    for(U P:fl){if(!mod)break;for(U X:fa)if((X&~P)==0)for(U Y:fa)if((Y&~P)==0&&rk[X]+rk[Y]!=rk[X&Y]+rk[X|Y]){mod=false;break;}}
    bool h=kena(bb)||adaf(bb);bool sm=__builtin_popcount(bb)<=be;
    perb[mod?(r>=3?2:1):0]++; if(mod&&be>=2&&r>=3)perb[3]++;if(!h||!sm){ketat[mod?1:0]++;if(ketat[mod?1:0]<=1){printf("leks gagal mod=%d: m=%d r=%d rank=%d beta=%d B=%x C=%x: %s selang:",mod,m,r,rn,be,bb,C,ds.c_str());for(int e=0;e<m;e++)printf(" (%d,%d)",l[e],u[e]);puts("");}}
   }
  }}
 printf("jenis %d matroid %ld keadaan %ld gagal %ld | kelas (0 tak modular, 1 modular r<=2, 2 modular r>=3, 3 di antaranya beta>=2):",jenis,mat,tot,gagal);for(auto&p:perb)printf(" %d:%ld",p.first,p.second);printf(" | gagal (0 tak modular, 1 modular):");for(auto&p:ketat)printf(" %d:%ld",p.first,p.second);puts("");}
