// Lawan kontinu untuk LP-PIVOT berambang acak (penyuntingan digraf).
// Aturan 0..B-1: tertaut, r seragam pada kotak b, rO=r, rI=1-r. Aturan B+B*i+j: rO, rI saling bebas pada kotak i, j.
#include <vector>
#include <array>
#include <set>
#include <random>
#include <algorithm>
#include <cmath>
#include <omp.h>
using namespace std;
static int B; static int id[3][3]={{-1,0,1},{2,-1,3},{4,5,-1}};
static vector<array<int,6>> st;
extern "C" int mulai(int b){B=b;st.clear();set<array<int,6>> z;array<int,6>a;a.fill(0);z.insert(a);st.push_back(a);
 for(size_t h=0;h<st.size();h++){auto s=st[h];for(int O=0;O<8;O++)for(int I=0;I<8;I++){auto t=s;bool ok=true;
  for(int x=0;x<3&&ok;x++)for(int y=0;y<3;y++)if(x!=y){int w=(I>>x&1)&&(O>>y&1),m=((O>>x&1)&&!(O>>y&1))||((I>>y&1)&&!(I>>x&1));
   if(w&&m){ok=false;break;}int q=w?1:(m?2:0),e=id[x][y];if(q){if(t[e]&&t[e]!=q){ok=false;break;}t[e]=q;}}
  if(ok&&z.insert(t).second)st.push_back(t);}}
 return st.size();}
static inline double cl(double x){return x<0?0:x>1?1:x;}
static inline double len(double a,double b){return b>a?b-a:0;}
// peluang + dan - untuk pasangan xy pada pivot p; u=d(p,x),v=d(p,y),xp=d(x,p),yp=d(y,p)
static void ev(int r,double u,double v,double xp,double yp,double&P,double&N){
 if(r<B){double lo=(double)r/B,hi=lo+1./B;auto c=[&](double x){return min(hi,max(lo,x));};
  double a1=c(u),a2=c(v),b1=c(1-xp),b2=c(1-yp); // -: (a1,a2] u [b1,b2); +: (a2,b1)
  double A=len(a1,a2),C=len(b1,b2),ov=len(max(a1,b1),min(a2,b2));if(A==0||C==0)ov=0;
  N=(A+C-ov)*B;P=len(a2,b1)*B;return;}
 r-=B;int i=r/B,j=r%B;auto F=[&](int k,double x){return cl(x*B-k);}; // P(r<=x)
 double A=max(0.,F(i,v)-F(i,u)),C=max(0.,F(j,xp)-F(j,yp));N=A+C-A*C;P=(1-F(i,v))*(1-F(j,xp));}
static const int PP[3][2]={{1,2},{0,2},{0,1}};
extern "C" void vektor(const double*d,const int*s,int ty,double*co,double*lp){ // per aturan
 double e[6];for(int k=0;k<6;k++)e[k]=s[k]==1?-1:s[k]==2?2:d[k];
 for(int r=0;r<B+B*B;r++){co[r]=lp[r]=0;for(int p=0;p<3;p++)for(int h=0;h<2;h++){int x=PP[p][h],y=PP[p][1-h],k=id[x][y];if(s[k])continue;double P,N;
  ev(r,e[id[p][x]],e[id[p][y]],e[id[x][p]],e[id[y][p]],P,N);bool non=ty>>k&1;co[r]+=non?P:N;lp[r]+=(P+N)*(non?1-d[k]:d[k]);}}}
static double nil(const double*d,const array<int,6>&s,int ty,const vector<pair<int,double>>&mu,double rho){
 double e[6],t=0;for(int k=0;k<6;k++)e[k]=s[k]==1?-1:s[k]==2?2:d[k];
 for(int p=0;p<3;p++)for(int h=0;h<2;h++){int x=PP[p][h],y=PP[p][1-h],k=id[x][y];if(s[k])continue;double p1=0,n1=0;
  for(auto&m:mu){double P,N;ev(m.first,e[id[p][x]],e[id[p][y]],e[id[x][p]],e[id[y][p]],P,N);p1+=m.second*P;n1+=m.second*N;}
  bool non=ty>>k&1;t+=(non?p1:n1)-rho*(p1+n1)*(non?1-d[k]:d[k]);}
 return t;}
static void perbaiki(double*d){for(int i=0;i<6;i++)d[i]=cl(d[i]);
 for(int z=0;z<2;z++)for(int l=0;l<3;l++)for(int i=0;i<3;i++)for(int j=0;j<3;j++)if(i!=j&&j!=l&&i!=l)d[id[i][j]]=min(d[id[i][j]],d[id[i][l]]+d[id[l][j]]);}
extern "C" int lawan(const double*mu,double rho,int mulaiN,int seed,int maks,double*D,int*Sx,int*Ty,double*val){
 vector<pair<int,double>> m;for(int r=0;r<B+B*B;r++)if(mu[r]>1e-10)m.push_back({r,mu[r]});
 struct R{double v;array<double,6>d;int s,t;};vector<R> all;
 #pragma omp parallel
 {mt19937_64 g(seed*1000+omp_get_thread_num());uniform_real_distribution<double>U(0,1);normal_distribution<double>Z;vector<R> loc;
 #pragma omp for schedule(dynamic,50)
 for(int q=0;q<mulaiN;q++){int si=(q%2)?0:g()%st.size();int ty=g()%64;double d[6];
  double sk=U(g)<.5?1:.6;for(int i=0;i<6;i++)d[i]=U(g)*sk;if(U(g)<.4){double a=U(g)*.6;for(int i=0;i<6;i++)d[i]=(g()&1)?a:2*a;}perbaiki(d);
  double v=nil(d,st[si],ty,m,rho),h=.2;
  for(int it=0;it<500&&h>1e-6;it++){double e[6];int tt=ty;for(int i=0;i<6;i++)e[i]=d[i]+((g()%3)?h*Z(g):0);if(g()%12==0)tt^=1<<(g()%6);perbaiki(e);double w=nil(e,st[si],tt,m,rho);
   if(w>v){v=w;ty=tt;copy(e,e+6,d);h*=1.3;}else h*=.93;}
  if(v>1e-7){R r;r.v=v;copy(d,d+6,r.d.begin());r.s=si;r.t=ty;loc.push_back(r);}}
 #pragma omp critical
 all.insert(all.end(),loc.begin(),loc.end());}
 sort(all.begin(),all.end(),[](const R&a,const R&b){return a.v>b.v;});int c=0;
 for(auto&r:all){if(c>=maks)break;for(int i=0;i<6;i++){D[6*c+i]=r.d[i];Sx[6*c+i]=st[r.s][i];}Ty[c]=r.t;val[c]=r.v;c++;}
 return c;}
