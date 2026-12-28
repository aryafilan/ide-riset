// L-007: PIVOT untuk perbaikan T-transitif. Rantai 0..h, SEMUA t-norm diskret pada rantai itu.
// Diperiksa eksak (semua urutan pivot): (1) tak ada segitiga rusak baru; (2) tiap busur berubah searah saja;
// (3) harapan banyak perubahan tiap busur <= f(b)=H_{b+2}-3/2 dan < h; (4) hasil T-transitif; (5) E[biaya] <= C*maks_f*OPT, C=3 (simetris) atau 6 (berarah).
// OPT eksak: himpunan busur S terkecil sehingga penutup-T dari sisanya tidak melebihi R di luar S.
// pakai: ./a n h simetris(0/1) sampel benih mode(0 acak, 1 mendaki rasio)
#include <bits/stdc++.h>
using namespace std; typedef vector<vector<int>> M; int n,h; bool sym; M T,E; mt19937_64 rg;
struct Res{double cost; M arah; vector<vector<double>> mod;}; long langgar[6]; 
vector<M> tnorm(){ vector<M> out; vector<pair<int,int>> c; for(int a=1;a<h;a++)for(int b=a;b<h;b++)c.push_back({a,b});
  M t(h+1,vector<int>(h+1,0)); for(int a=0;a<=h;a++)t[a][h]=t[h][a]=a;
  function<void(size_t)> go=[&](size_t k){ if(k==c.size()){ for(int a=1;a<h;a++)for(int b=1;b<h;b++)for(int d=1;d<h;d++)if(t[t[a][b]][d]!=t[a][t[b][d]])return; out.push_back(t);return;}
    auto [a,b]=c[k]; for(int v=max(t[a-1][b],t[a][b-1]);v<=a;v++){t[a][b]=t[b][a]=v;go(k+1);} t[a][b]=t[b][a]=0;}; 
  go(0); vector<M> ok; for(auto&x:out){bool g=true;for(int a=0;a<h;a++)for(int b=0;b<=h;b++)if(x[a][b]>x[a+1][b])g=false; if(g)ok.push_back(x);} return ok;}
void setT(const M&t){T=t;E=t;for(int a=0;a<=h;a++)for(int b=0;b<=h;b++){int z=0;for(int c=0;c<=h;c++)if(T[a][c]<=b)z=c;E[a][b]=z;}}
#define FOR(x) for(int x=0;x<n;x++)
bool rusak(const M&x,int j,int l,int k){return x[j][k]<T[x[j][l]][x[l][k]];}
double rek(const M&x,int hid,M ar,double p,vector<vector<double>>&mod){ int c=__builtin_popcount(hid); if(c<=2){FOR(j)FOR(l)FOR(k)if(j!=l&&l!=k&&j!=k&&rusak(x,j,l,k))langgar[5]++; return 0;} double s=0;
  FOR(i)if(hid>>i&1){ M y=x,a2=ar; int ch=0; int r=hid&~(1<<i);
    FOR(j)FOR(k)if(j!=k&&(r>>j&1)&&(r>>k&1)){int lo=T[x[j][i]][x[i][k]],hi=min(E[x[i][j]][x[i][k]],E[x[k][i]][x[j][i]]); if(lo>hi)langgar[4]++;
      int v=min(max(x[j][k],lo),hi); if(v!=x[j][k]){int d=v>x[j][k]?1:-1; if(ar[j][k]==-d)langgar[1]++; a2[j][k]=d; y[j][k]=v; ch++; mod[j][k]+=p/c;}}
    FOR(j)FOR(l)FOR(k)if(j!=l&&l!=k&&j!=k&&(r>>j&1)&&(r>>l&1)&&(r>>k&1)&&rusak(y,j,l,k)&&!rusak(x,j,l,k))langgar[0]++;
    s+=(ch+rek(y,r,a2,p/c,mod))/c;} return s;}
int opt(const M&R){ vector<pair<int,int>> e; FOR(j)FOR(k)if(j!=k&&(!sym||j<k))e.push_back({j,k}); int m=e.size(),best=m; 
  vector<int> ord(1<<m); for(int s=0;s<1<<m;s++){ if(__builtin_popcount(s)>=best)continue; M d=R; for(int i=0;i<m;i++)if(s>>i&1){d[e[i].first][e[i].second]=0;if(sym)d[e[i].second][e[i].first]=0;}
    FOR(l)FOR(j)FOR(k)if(j!=k)d[j][k]=max(d[j][k],T[d[j][l]][d[l][k]]); bool ok=true; for(int i=0;i<m&&ok;i++)if(!(s>>i&1)&&d[e[i].first][e[i].second]>R[e[i].first][e[i].second])ok=false;
    if(ok)best=__builtin_popcount(s);} return best;}
int main(int c,char**v){ n=atoi(v[1]);h=atoi(v[2]);sym=atoi(v[3]);long N=atol(v[4]);rg.seed(atoi(v[5]));int mode=atoi(v[6]); auto ts=tnorm(); double C=sym?3:6;
  double best=0,bm=0; M bR,bT; vector<double> H(n+3,0); for(int i=1;i<n+3;i++)H[i]=H[i-1]+1./i;
  auto nilai=[&](const M&R,bool cek){ vector<vector<double>> mod(n,vector<double>(n,0)); double co=rek(R,(1<<n)-1,M(n,vector<int>(n,0)),1,mod); if(sym)co/=2; int o=opt(R); double mf=0;
    FOR(j)FOR(k)if(j!=k){int b=0;FOR(i)if(i!=j&&i!=k)b+=rusak(R,j,i,k)||rusak(R,i,j,k)||rusak(R,j,k,i); if(mod[j][k]>H[b+2]-1.5+1e-9)langgar[2]++; mf=max(mf,mod[j][k]);}
    bm=max(bm,mf); if(co>C*mf*o+1e-9)langgar[3]++; return o?co/o:0.;};
  auto acak=[&](){M R(n,vector<int>(n,h));FOR(j)FOR(k)if(j!=k){if(sym&&k<j)R[j][k]=R[k][j];else R[j][k]=rg()%(h+1);}return R;};
  for(auto&t:ts){setT(t); if(mode==0)for(long q=0;q<N;q++){M R=acak();double r=nilai(R,1);if(r>best)best=r,bR=R,bT=t;}
    else for(long q=0;q<N;q++){M R=acak();double r=nilai(R,1);for(int g=0;g<150;g++){M S=R;int z=1+rg()%2;while(z--){int j=rg()%n,k=rg()%n;if(j==k)continue;S[j][k]=rg()%(h+1);if(sym)S[k][j]=S[j][k];}double w=nilai(S,1);if(w>=r)r=w,R=S;}if(r>best)best=r,bR=R,bT=t;}}
  printf("n=%d h=%d %s t-norm=%zu | pelanggaran baru,balik,f,rasio,selang,hasil = %ld %ld %ld %ld %ld %ld | maks E[ubah busur]=%.4f (batas %.4f) | maks E[biaya]/OPT=%.4f\n",n,h,sym?"simetris":"berarah",ts.size(),langgar[0],langgar[1],langgar[2],langgar[3],langgar[4],langgar[5],bm,H[n]-1.5,best);
  printf("  R=");FOR(j){FOR(k)printf("%d",bR[j][k]);printf(" ");}puts("");}
