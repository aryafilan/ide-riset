// Oracle: untuk tabel hasil pivot, cari konfigurasi tripel yang paling melanggar.
// Simbol pasangan: 0='+', 1='-', 2..2+K = busur d=0..K, 3+K..3+2K = bukan busur d=0..K.
#include <vector>
#include <set>
#include <array>
#include <algorithm>
#include <cstring>
#include <omp.h>
using namespace std;
static int K,S; static vector<array<unsigned char,6>> conf;
// urutan pasangan: 01,02,10,12,20,21
static int id[3][3]={{-1,0,1},{2,-1,3},{4,5,-1}};
extern "C" int siapkan(int k,int hapus){
  K=k;S=2*(K+1)+2;conf.clear();
  // keadaan terjangkau
  set<array<int,6>> st; vector<array<int,6>> q; array<int,6> a0; a0.fill(0); st.insert(a0); q.push_back(a0); //0 belum,1 +,2 -
  for(size_t h=0;h<q.size();h++){auto s=q[h];
    for(int O=0;O<8;O++)for(int I=0;I<8;I++){auto t=s;bool ok=true;
      for(int x=0;x<3&&ok;x++)for(int y=0;y<3;y++)if(x!=y){int w=0;
        if((I>>x&1)&&(O>>y&1))w=1;
        int m=0; if((O>>x&1)&&!(O>>y&1))m=1; if((I>>y&1)&&!(I>>x&1))m=1;
        if(w&&m){ok=false;break;} // tidak mungkin
        int z=w?1:(m?2:0); int e=id[x][y];
        if(z){if(t[e]&&t[e]!=z){ok=false;break;} t[e]=z;}}
      if(ok&&st.insert(t).second)q.push_back(t);}}
  set<array<unsigned char,6>> out; int d[6];
  long tot=1;for(int i=0;i<6;i++)tot*=K+1;
  vector<array<unsigned char,6>> v;
  for(long c=0;c<tot;c++){long z=c;for(int i=0;i<6;i++){d[i]=z%(K+1);z/=K+1;}
    bool ok=true;for(int i=0;i<3&&ok;i++)for(int j=0;j<3&&ok;j++)if(i!=j){int l=3-i-j;if(d[id[i][j]]>d[id[i][l]]+d[id[l][j]])ok=false;}
    if(!ok)continue;
    for(auto&s:q){int u=0;int us[6];for(int e=0;e<6;e++)if(!s[e])us[u++]=e;
      if(u==0)continue;
      for(int m=0;m<(1<<u);m++){array<unsigned char,6> r;bool g=true;
        for(int e=0;e<6;e++)if(s[e])r[e]=s[e]-1;
        for(int b=0;b<u;b++){int e=us[b];bool non=m>>b&1; if(hapus&&non&&d[e]!=K){g=false;break;} r[e]=non?3+K+d[e]:2+d[e];}
        if(g)v.push_back(r);}}
    if(v.size()>30000000){sort(v.begin(),v.end());v.erase(unique(v.begin(),v.end()),v.end());}}
  sort(v.begin(),v.end());v.erase(unique(v.begin(),v.end()),v.end());conf.swap(v);
  return (int)conf.size();}
// tab[S^4][4]: simbol pj,pk,jp,kp -> P(jk +),P(jk -),P(kj +),P(kj -)
// val per simbol: nilai[s][0]=biaya bila +  - rho*lp ; [1]= biaya bila - - rho*lp ; 0 untuk yang sudah diputus
extern "C" int cari(const float*tab,const float*nilai,int banyak,int*hasil,float*pel){
  long n=conf.size();int T=omp_get_max_threads();vector<vector<pair<float,long>>> L(T);
  static const int P[3][2]={{1,2},{0,2},{0,1}};
  #pragma omp parallel
  {auto&l=L[omp_get_thread_num()];float batas=1e-7;
  #pragma omp for
  for(long c=0;c<n;c++){auto&s=conf[c];float t=0;
    for(int p=0;p<3;p++){int j=P[p][0],k=P[p][1];
      long ix=((s[id[p][j]]*(long)S+s[id[p][k]])*S+s[id[j][p]])*S+s[id[k][p]];const float*w=tab+4*ix;
      int a=s[id[j][k]],b=s[id[k][j]];
      t+=w[0]*nilai[2*a]+w[1]*nilai[2*a+1]+w[2]*nilai[2*b]+w[3]*nilai[2*b+1];}
    if(t>batas){l.push_back({-t,c});if((int)l.size()>20*banyak){nth_element(l.begin(),l.begin()+banyak,l.end());l.resize(banyak);batas=0;for(auto&x:l)batas=max(batas,1e-7f);float mn=1e9;for(auto&x:l)mn=min(mn,-x.first);batas=mn;}}}
  }
  vector<pair<float,long>> A;for(auto&l:L)A.insert(A.end(),l.begin(),l.end());sort(A.begin(),A.end());
  int m=min((int)A.size(),banyak);for(int i=0;i<m;i++){for(int e=0;e<6;e++)hasil[6*i+e]=conf[A[i].second][e];pel[i]=-A[i].first;}
  return m;}
