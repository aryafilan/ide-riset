/* Uji sertifikat_pasangan.c pada instance Teorema 1 (Subset Sum) dengan Lema celah.
 * Kompilasi: gcc -O2 -DEPS=1e-4 -Dmain=main_asli -o ss sertifikat_subsetsum.c -lm
 * Penggunaan: ./ss n bit banyak_instance. Keluaran per instance: jawaban SS (pemrograman dinamis),
 * hasil solver (1 langgar, 0 sertifikat, -1 batas simpul), simpul, dan margin teoretis. */
#include "sertifikat_pasangan.c"
#undef main
int main(int argc,char**argv){int nn=atoi(argv[1]),bit=atoi(argv[2]),R=atoi(argv[3]);srand(11);
  for(int r=0;r<R;r++){long s[N];long T=0,tot=0;
    int par=r%2; /* r ganjil: semua s genap dan T ganjil, jadi jawabannya tidak */
    for(int j=0;j<nn;j++){s[j]=1+rand()%((1L<<bit));if(par)s[j]*=2;tot+=s[j];}
    T=tot/2;if(par)T|=1; int yes;
    { /* DP subset sum */ char*dp=calloc(T+1,1);dp[0]=1;for(int j=0;j<nn;j++)for(long t=T;t>=s[j];t--)if(dp[t-s[j]])dp[t]=1;yes=dp[T];free(dp);}
    long mu=s[0];for(int j=0;j<nn;j++)if(s[j]<mu)mu=s[j];
    n=nn+1;double l[N],h[N];
    xi[0]=.5;xk[0]=(1-(double)mu/T*(1-1.0/(4*T)))/2;l[0]=h[0]=.5;
    for(int j=0;j<nn;j++){xi[j+1]=.5;xk[j+1]=(1+(double)mu/s[j])/2;l[j+1]=0;h[j+1]=s[j]/(2.0*T);}
    /* margin teoretis jawaban ya: C_k-1/2 pada w biner */
    double marg=(double)mu/T/(4.0*T)*0.25; /* sum c_j w_j^2 dengan w0=1/2 */
    nodes=0;int res=solve(l,h,0,1,0);
    printf("%d %d %ld %.2e\n",yes,res,nodes,marg);}
}
