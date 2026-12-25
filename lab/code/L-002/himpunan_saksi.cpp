// Uji eksak Dugaan Q.3 (L-002): adakah W, |W|<=beta_r+1, yang mengenai setiap sertifikat?
// Kriteria: W TIDAK mengenai semua sertifikat <=> ada tau dan flat P berperingkat r dengan
//   M_tau <= P, W cap A_tau <= P, dan P = cl(P cap A_tau \ (W \ M_tau)).
// M_tau={u<tau}, A_tau={l<tau}. Elemen terkueri: l=u (tidak pernah di A\M).
// Pakai: ./himpunan_saksi jenis benih detik mmaks   (jenis 0 graf, p=2,3,5 matroid linear acak)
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
   int sz=1+R(12);vector<int>l(m),u(m);for(int i=0;i<m;i++){l[i]=R(sz)*2;u[i]=l[i]+2*R(sz)+(R(4)?1:0);if(u[i]==l[i])u[i]=l[i];}
   // ambang tau: M={u<tau},A={l<tau}; ujung terbuka: titik tau setengah + tepat di ujung
   set<int>T;for(int i=0;i<m;i++)T.insert({4*l[i]+1,4*l[i]-1,4*u[i]-1,4*u[i]+1});
   // selang [l,u] disempitkan (4l+... ) : l'=4l, u'=4u (sudah berbeda dari tau ganjil)
   vector<pair<U,U>>MA;bool pasti=false;for(int t:T){U M=0,A=0;for(int i=0;i<m;i++){if(4*u[i]<t)M|=1u<<i;if(4*l[i]<t)A|=1u<<i;}
     if(rk[M]>=r&&rk[A]<=r)pasti=true; if(rk[M]<=r&&rk[A]>=r)MA.push_back({M,A});}
   if(pasti)continue; sort(MA.begin(),MA.end());MA.erase(unique(MA.begin(),MA.end()),MA.end());
   auto kena=[&](U W){for(auto&q:MA){U M=q.first,A=q.second;for(U P:fl)if((M&~P)==0&&((W&A)&~P)==0&&rk[P&A&~(W&~M)]==r)return false;}return true;};
   tot++;int best=99;for(int s=1;s<=m&&best==99;s++){for(U W=(1u<<s)-1;W<=F;){if(kena(W)){best=s;break;}U c=W&-W,q=W+c;W=(((q^W)>>2)/c)|q;if(!c)break;}}
   perb[best-be]++; if(best==be+1)ketat[be]++;
   if(best>be+1){gagal++;if(gagal<=3){printf("GAGAL m=%d r=%d rank=%d beta=%d min=%d mat: %s selang:",m,r,rn,be,best,ds.c_str());for(int i=0;i<m;i++)printf(" (%d,%d)",l[i],u[i]);puts("");}}
  }}
 printf("jenis %d matroid %ld keadaan %ld gagal %ld | min-beta:",jenis,mat,tot,gagal);for(auto&p:perb)printf(" %d:%ld",p.first,p.second);printf(" | ketat beta:");for(auto&p:ketat)printf(" %d:%ld",p.first,p.second);puts("");}
