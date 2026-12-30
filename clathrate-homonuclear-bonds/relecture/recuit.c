// recuit simule ; entree: N M puis M aretes ; args: graine balayages essais
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>
static uint64_t s=1;static inline double r(){s^=s<<13;s^=s>>7;s^=s<<17;return (s>>11)/9007199254740992.0;}
int main(int c,char**v){int N,M;s=atoi(v[1])*7919+13;long B=atol(v[2]);int R=atoi(v[3]);scanf("%d %d",&N,&M);int(*nb)[4]=malloc(N*16),*d=calloc(N,4);char*x=malloc(N);
for(int i=0;i<M;i++){int a,b;scanf("%d %d",&a,&b);nb[a][d[a]++]=b;nb[b][d[b]++]=a;}
int best=1e9;for(int q=0;q<R;q++){int E=0;for(int i=0;i<N;i++)x[i]=r()<.5;for(int i=0;i<N;i++)for(int k=0;k<4;k++)E+=x[i]==x[nb[i][k]];E/=2;
for(long b=0;b<B;b++){double T=1.2*pow(.12/1.2,(double)b/B);double w[5];for(int k=0;k<5;k++)w[k]=exp(-(double)k/T);
for(int j=0;j<N;j++){int i=r()*N,h=0;for(int k=0;k<4;k++)h+=x[i]==x[nb[i][k]];int D=4-2*h;if(D<=0||r()<w[D]){x[i]^=1;E+=D;if(E<best)best=E;}}}}
printf("%d\n",best);}
