/* Enumeration des benzenoides (polyhexes plans sans trou) par nombre d'hexagones h
   et de sommets internes ni, avec test de Kekule (couplage parfait).
   Redelmeier sur polyhexes fixes ; poids |Stab|/12 pour compter les formes libres.
   Usage : benz N NP PID   (N <= 16) ; sortie : lignes "h ni total12 kek12 " (sommes de |Stab|, a diviser par 12)
   et "H h libres12 sanstrou12". */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define MAXN 17
#define W 64
#define OFF 24
static int N,NP,PID,D=6;
static unsigned char occ[W][W], reach[W][W];
static int cq[MAXN],cr[MAXN];
static int uq[4000],ur[4000];
static const int dq[6]={1,0,-1,-1,0,1}, dr[6]={0,1,1,0,-1,-1};
static unsigned long long tot[MAXN][64],kek[MAXN][64],freeAll[MAXN],freeSC[MAXN],fixedAll[MAXN];
static long long nodeidx=0;
/* sommets : type 0 = T(a,b), 1 = B(a,b) */
static unsigned char vc[2][W][W];
static int vid[2][W][W];
static int tl[80][2],nt,bl[80][2],nb;
static int adjn[80],adj[80][3],matchB[80];
static long long seen[80],stamp; /* 64 bits : en int, stamp depassait 2^31 a N = 16 (relecture du 28/12) */
static int aug(int u){for(int k=0;k<adjn[u];k++){int v=adj[u][k];if(seen[v]==stamp)continue;seen[v]=stamp;if(matchB[v]<0||aug(matchB[v])){matchB[v]=u;return 1;}}return 0;}
static inline int O(int q,int r){return occ[q+OFF][r+OFF];}
static void analyse(int n){
  fixedAll[n]++;
  nt=nb=0; int A=0;
  static const int cT[3][2]={{0,0},{0,1},{-1,1}}; /* T(q,r),T(q,r+1),T(q-1,r+1) */
  static const int cB[3][2]={{0,0},{1,-1},{0,-1}}; /* B(q,r),B(q+1,r-1),B(q,r-1) */
  for(int i=0;i<n;i++){int q=cq[i]+OFF,r=cr[i]+OFF;
    for(int k=0;k<3;k++){int a=q+cT[k][0],b=r+cT[k][1]; if(!vc[0][a][b]++){tl[nt][0]=a;tl[nt][1]=b;nt++;}
      a=q+cB[k][0];b=r+cB[k][1]; if(!vc[1][a][b]++){bl[nb][0]=a;bl[nb][1]=b;nb++;}}
    for(int k=0;k<3;k++) if(occ[q+dq[k]][r+dr[k]])A++;
  }
  int V=nt+nb,n3=0;
  for(int i=0;i<nt;i++) if(vc[0][tl[i][0]][tl[i][1]]==3)n3++;
  for(int i=0;i<nb;i++) if(vc[1][bl[i][0]][bl[i][1]]==3)n3++;
  int E=6*n-A; int holes=1-(V-E+n);
  /* stabilisateur */
  int st=0;
  for(int g=0;g<12;g++){
    int tq[MAXN],tr[MAXN],mq=0,mr=0;
    for(int i=0;i<n;i++){int q=cq[i],r=cr[i];
      if(g>=6){int t=q;q=r;r=t;}
      for(int k=0;k<g%6;k++){int t=q;q=-r;r=t+r;}
      tq[i]=q;tr[i]=r; if(i==0||r<mr||(r==mr&&q<mq)){mq=q;mr=r;}}
    int ok=1;
    for(int i=0;i<n&&ok;i++){int q=tq[i]-mq,r=tr[i]-mr; if(q<-OFF+1||q>=W-OFF-1||r<0||r>=W-OFF-1||!O(q,r))ok=0;}
    st+=ok;
  }
  freeAll[n]+=st;
  if(holes==0){
    freeSC[n]+=st; tot[n][n3]+=st;
    if(nt==nb){
      for(int i=0;i<nb;i++){vid[1][bl[i][0]][bl[i][1]]=i;matchB[i]=-1;}
      for(int i=0;i<nt;i++){int a=tl[i][0],b=tl[i][1];adjn[i]=0;
        /* T(a,b)~B(a+1,b-1) si cellule (a,b) ou (a+1,b-1) ; ~B(a,b-1) si (a,b) ou (a,b-1) ; ~B(a+1,b-2) si (a,b-1) ou (a+1,b-1) */
        int c0=occ[a][b],c1=occ[a][b-1],c2=occ[a+1][b-1];
        if(c0||c2)adj[i][adjn[i]++]=vid[1][a+1][b-1];
        if(c0||c1)adj[i][adjn[i]++]=vid[1][a][b-1];
        if(c1||c2)adj[i][adjn[i]++]=vid[1][a+1][b-2];
      }
      int m=0;
      for(int i=0;i<nt;i++){stamp++;if(aug(i))m++;else break;}
      if(m==nt)kek[n][n3]+=st;
    }
  }
  for(int i=0;i<nt;i++)vc[0][tl[i][0]][tl[i][1]]=0;
  for(int i=0;i<nb;i++)vc[1][bl[i][0]][bl[i][1]]=0;
}
static void rec(int n,int ustart,int uend){
  /* n cellules posees ; liste non essayee uq[ustart..uend) */
  for(int i=ustart;i<uend;i++){
    int q=uq[i],r=ur[i];
    cq[n]=q;cr[n]=r;occ[q+OFF][r+OFF]=1;
    int sz=n+1,go=1;
    if(sz==D){ long long id=nodeidx++; if(id%NP!=PID)go=0; }
    if(go){
      if(sz>=D||PID==0) analyse(sz);
      if(sz<N){
        int ne=uend;
        for(int k=0;k<6;k++){int a=q+dq[k],b=r+dr[k];
          if(b<0||(b==0&&a<0))continue;
          if(reach[a+OFF][b+OFF])continue;
          reach[a+OFF][b+OFF]=1;uq[ne]=a;ur[ne]=b;ne++;}
        rec(sz,i+1,ne);
        for(int j=uend;j<ne;j++)reach[uq[j]+OFF][ur[j]+OFF]=0;
      }
    }
    occ[q+OFF][r+OFF]=0;
  }
}
int main(int argc,char**argv){
  N=atoi(argv[1]);NP=atoi(argv[2]);PID=atoi(argv[3]);
  if(N<D){D=N+1;if(PID)return 0;}
  uq[0]=0;ur[0]=0;reach[OFF][OFF]=1;
  rec(0,0,1);
  for(int h=1;h<=N;h++){printf("H %d %llu %llu %llu\n",h,fixedAll[h],freeAll[h],freeSC[h]);
    for(int k=0;k<64;k++)if(tot[h][k])printf("%d %d %llu %llu\n",h,k,tot[h][k],kek[h][k]);}
  return 0;
}
