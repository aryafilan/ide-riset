// L-003, sesi 2026-12-25 02.32 WIB: iterasi nilai untuk jendela k bit (dipakai kc.py).
#include <stdlib.h>
#include <string.h>
#include <math.h>
static float *V=0;static size_t gZ=0;
double solve(int n,double r,double F,const int*p,int K,int it,double tol,int warm){
  int N=1<<n,M=N-1,L=K+1;size_t Z=(size_t)N*L;
  if(gZ!=Z){free(V);V=calloc(Z,4);gZ=Z;}
  if(!warm)memset(V,0,Z*4);
  float *W=malloc(Z*4);float R=r;
  for(int i=0;i<it;i++){
    float d=0;
    #pragma omp parallel for reduction(max:d) schedule(static)
    for(int s=0;s<N;s++){
      float b=(s>>(n-1))?F:0;const float*a0=V+(size_t)((s<<1)&M)*L,*a1=a0+L;float*w=W+(size_t)s*L;const float*v=V+(size_t)s*L;int q=p[s];
      float ik=1.0f/K;
      for(int k=q;k<L;k++){float z=a0[k]>a1[k]?a0[k]:a1[k];w[k]=k*ik-b+R*z;}
      for(int k=0;k<q;k++)w[k]=w[q];
      float e=0;for(int k=q;k<L;k++){float g=fabsf(w[k]-v[k]);e=e>g?e:g;}
      if(e>d)d=e;
    }
    float*t=V;V=W;W=t;if(d<tol)break;
  }
  free(W);float mx=-1e9;for(int s=0;s<N;s++)if(V[(size_t)s*L]>mx)mx=V[(size_t)s*L];
  return mx;
}
void val0(int N,int K,float*o){for(int s=0;s<N;s++)o[s]=V[(size_t)s*(K+1)];}
void path(int n,const int*p,const double*pe,int K,int s,int J,int*arg,int*bit){
  int M=(1<<n)-1,k=0,a=-1;double pm=-1;
  for(int j=0;j<J;j++){
    if(pe[s]>pm){pm=pe[s];a=s;} if(p[s]>k)k=p[s];
    arg[j]=a;bit[j]=s>>(n-1);
    float v0=V[(size_t)((s<<1)&M)*(K+1)+k],v1=V[(size_t)(((s<<1)&M)|1)*(K+1)+k];
    int b=v1>v0; if(j>=J-n)b=0; s=((s<<1)&M)|b;
  }
}
