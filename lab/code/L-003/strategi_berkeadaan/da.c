// L-003, sesi 2026-12-25 02.32 WIB: iterasi nilai untuk lawan terburuk pada otomaton keadaan (dipakai em.py).
#include <stdlib.h>
#include <string.h>
#include <math.h>
// otomaton umum: N keadaan, pred[ps[s]..ps[s+1]) = pendahulu; b[s]=bit terbaru
static float *V=0;static size_t gZ=0;
double solve(int N,const int*ps,const int*pr,const int*b,double r,double F,const int*p,int K,int it,double tol,int warm){
  int L=K+1;size_t Z=(size_t)N*L;
  if(gZ!=Z){free(V);V=calloc(Z,4);gZ=Z;}
  if(!warm)memset(V,0,Z*4);
  float *W=malloc(Z*4);float R=r,ik=1.0f/K;
  for(int i=0;i<it;i++){
    float d=0;
    #pragma omp parallel for reduction(max:d) schedule(static,256)
    for(int s=0;s<N;s++){
      float c=b[s]?F:0;float*w=W+(size_t)s*L;const float*v=V+(size_t)s*L;int q=p[s];
      for(int k=q;k<L;k++)w[k]=-1e6;
      for(int e=ps[s];e<ps[s+1];e++){const float*a=V+(size_t)pr[e]*L;for(int k=q;k<L;k++)w[k]=w[k]>a[k]?w[k]:a[k];}
      float g=0;
      for(int k=q;k<L;k++){w[k]=k*ik-c+R*w[k];if(w[k]<-1e5f)w[k]=-1e6;}
      for(int k=0;k<q;k++)w[k]=w[q];
      for(int k=q;k<L;k++){float h=fabsf(w[k]-v[k]);g=g>h?g:h;}
      if(g>d)d=g;
    }
    float*t=V;V=W;W=t;if(d<tol)break;
  }
  free(W);float mx=-1e9;for(int s=0;s<N;s++)if(V[(size_t)s*L]>mx)mx=V[(size_t)s*L];
  return mx;
}
void val0(int N,int K,float*o){for(int s=0;s<N;s++)o[s]=V[(size_t)s*(K+1)];}
void path(const int*ps,const int*pr,const int*b,const int*p,const double*pe,int K,int s,int J,int*arg,int*bit){
  int k=0,a=-1;double pm=-1;
  for(int j=0;j<J;j++){
    if(pe[s]>pm){pm=pe[s];a=s;} if(p[s]>k)k=p[s];
    arg[j]=a;bit[j]=b[s];
    float m=-1e9;int t=-1;
    for(int e=ps[s];e<ps[s+1];e++){float v=V[(size_t)pr[e]*(K+1)+k];if(v>m){m=v;t=pr[e];}}
    s=t;
  }
}
