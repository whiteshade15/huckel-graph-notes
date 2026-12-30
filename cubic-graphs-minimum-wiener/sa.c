// Recuit simule : graphes cubiques connexes a n sommets, minimise l'indice de Wiener.
// usage: ./sa n graine iterations T0 T1 [cible]   -> imprime le meilleur W et les aretes
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <math.h>
#include <string.h>
#define MAXN 64
static int n, adj[MAXN][3];
static uint64_t s[2];
static inline uint64_t rnd(void){uint64_t a=s[0],b=s[1];s[0]=b;a^=a<<23;s[1]=a^b^(a>>17)^(b>>26);return s[1]+b;}
static int wiener(void){ // renvoie 1e9 si non connexe
  uint64_t nb[MAXN]; for(int v=0;v<n;v++) nb[v]=(1ULL<<adj[v][0])|(1ULL<<adj[v][1])|(1ULL<<adj[v][2]);
  int W=0; uint64_t all=(n==64)?~0ULL:((1ULL<<n)-1);
  for(int v=0;v<n;v++){ uint64_t seen=1ULL<<v, fr=seen; int d=0;
    while(fr){ d++; uint64_t nx=0; uint64_t f=fr; while(f){int u=__builtin_ctzll(f); f&=f-1; nx|=nb[u];}
      nx&=~seen; seen|=nx; fr=nx; W+=d*__builtin_popcountll(nx);} 
    if(seen!=all) return 1000000000; }
  return W/2; }
static int has(int u,int v){return adj[u][0]==v||adj[u][1]==v||adj[u][2]==v;}
static void rep(int u,int a,int b){for(int i=0;i<3;i++) if(adj[u][i]==a){adj[u][i]=b;return;}}
int main(int argc,char**argv){
  n=atoi(argv[1]); uint64_t seed=strtoull(argv[2],0,10); long iters=atol(argv[3]); double T0=atof(argv[4]),T1=atof(argv[5]);
  int target=argc>6?atoi(argv[6]):0;
  s[0]=seed*0x9E3779B97F4A7C15ULL+1; s[1]=seed^0xD1B54A32D192ED03ULL; for(int i=0;i<20;i++) rnd();
  // depart : appariement aleatoire de demi-aretes
  for(;;){ int st[3*MAXN],m=0; for(int v=0;v<n;v++) for(int i=0;i<3;i++) st[m++]=v;
    for(int i=m-1;i>0;i--){int j=rnd()%(i+1);int t=st[i];st[i]=st[j];st[j]=t;}
    int deg[MAXN]={0},ok=1; for(int i=0;i<m&&ok;i+=2){int u=st[i],v=st[i+1]; if(u==v) ok=0; else { for(int k=0;k<deg[u];k++) if(adj[u][k]==v) ok=0; if(ok){adj[u][deg[u]++]=v;adj[v][deg[v]++]=u;} } }
    if(ok && wiener()<1000000000) break; }
  int cur=wiener(), best=cur, badj[MAXN][3]; memcpy(badj,adj,sizeof adj);
  for(long it=0;it<iters;it++){
    double T=T0*pow(T1/T0,(double)it/iters);
    int a=rnd()%n, b=adj[a][rnd()%3], c=rnd()%n, d=adj[c][rnd()%3];
    if(a==c||a==d||b==c||b==d) continue; if(has(a,c)||has(b,d)) continue;
    // ab, cd -> ac, bd
    rep(a,b,c); rep(c,d,a); rep(b,a,d); rep(d,c,b);
    int w=wiener();
    if(w<=cur || (w<1000000000 && (rnd()>>11)*(1.0/9007199254740992.0) < exp((cur-w)/T))){ cur=w; if(w<best){best=w; memcpy(badj,adj,sizeof adj); if(best<=target) break;} }
    else { rep(a,c,b); rep(c,a,d); rep(b,d,a); rep(d,b,c); }
  }
  printf("%d",best); for(int v=0;v<n;v++) for(int i=0;i<3;i++) if(badj[v][i]>v) printf(" %d-%d",v,badj[v][i]); printf("\n");
  return 0; }
