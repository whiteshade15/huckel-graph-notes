// alpha.c : exposant critique alpha_n de l'indice de Trinajstic general, par enumeration
// de tous les arbres libres d'ordre n (decomposition par centroide).
// Usage : ./alpha n [part nparts]   -> une ligne de resultat + les arbres minimisants.
//         ./alpha n part nparts A  -> compte les arbres non etoiles avec F_T(A) < n-1 (unicite : on attend 1 au total).
// Compilation : gcc -O2 -o /tmp/tri/alpha alpha.c -lm
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#define MAXN 32
#define MAXS 14
// arbres enracines de taille s : liste de tableaux de parents (ordre prefixe, racine = 0)
static int cntR[MAXS+1]; static signed char *R[MAXS+1];
static int N;
// construction d'un multiensemble de sous-arbres : pile de (taille, indice)
static int stS[MAXN], stI[MAXN], stn;
static signed char par[MAXN];
static void build_from_stack(signed char *out, int total){ // racine 0 puis sous-arbres
  out[0]=-1; int pos=1;
  for(int k=0;k<stn;k++){ int s=stS[k]; signed char *t=R[s]+(long)stI[k]*s;
    out[pos]=0; for(int j=1;j<s;j++) out[pos+j]=t[j]+pos; pos+=s; }
  (void)total;
}
static long tmpcount; static signed char *tmpbuf; static int tmpsize;
static void genR(int rem,int maxs,int maxi){ // multiensembles en ordre decroissant (taille, indice)
  if(rem==0){ if(tmpbuf) build_from_stack(tmpbuf+tmpcount*tmpsize,tmpsize); tmpcount++; return; }
  for(int s=(rem<maxs?rem:maxs); s>=1; s--){
    int top=(s==maxs?maxi:cntR[s]-1);
    for(int i=top;i>=0;i--){ stS[stn]=s; stI[stn]=i; stn++; genR(rem-s,s,i); stn--; }
  }
}
static void make_rooted(int smax){
  cntR[1]=1; R[1]=malloc(1); R[1][0]=-1;
  for(int s=2;s<=smax;s++){
    tmpbuf=NULL; tmpcount=0; tmpsize=s; stn=0; genR(s-1,s-1,cntR[s-1]-1);
    cntR[s]=tmpcount; R[s]=malloc((long)tmpcount*s);
    tmpbuf=R[s]; tmpcount=0; stn=0; genR(s-1,s-1,cntR[s-1]-1); tmpbuf=NULL;
  }
}
// ---- evaluation d'un arbre
static double best=1e9, powtab[MAXN]; static double tabalpha=-1;
static long ntrees=0, nnear=0, nbelow=0; static int fixedmode=0; static double secondmargin=1e300;
static int deg[MAXN], adj[MAXN][MAXN];
static long hist[MAXN];
static int sub[MAXN], stk[MAXN];
static int dfs_size(int x,int p){ int s=1; for(int k=0;k<deg[x];k++){int y=adj[x][k]; if(y!=p) s+=dfs_size(y,x);} return sub[x]=s; }
static void dfs_pairs(int u,int x,int p,int d){
  stk[d]=x;
  if(d>0 && x>u){ int nv,nu;
    if(d&1){ nv=sub[stk[(d+1)/2]]; nu=N-nv; } else { nv=sub[stk[d/2+1]]; nu=N-sub[stk[d/2]]; }
    int e=nu-nv; if(e<0)e=-e; hist[e]++; }
  for(int k=0;k<deg[x];k++){int y=adj[x][k]; if(y!=p) dfs_pairs(u,y,x,d+1);}
}
static long double Fval(long double a){ long double s=0; for(int e=1;e<=N-2;e++) if(hist[e]) s+=hist[e]*powl((long double)e/(N-2),a); return s; }
static signed char bestpar[64][MAXN]; static int nbest=0;
static void settab(double a){ tabalpha=a; for(int e=0;e<=N-2;e++) powtab[e]=pow((double)e/(N-2),a); }
static void eval_tree(const signed char *p){
  ntrees++;
  for(int i=0;i<N;i++)deg[i]=0;
  for(int i=1;i<N;i++){ adj[i][deg[i]++]=p[i]; adj[(int)p[i]][deg[(int)p[i]]++]=i; }
  int leaves=0; for(int i=0;i<N;i++) if(deg[i]==1) leaves++;
  if(leaves==N-1) return; // etoile
  memset(hist,0,sizeof hist);
  for(int u=0;u<N;u++){ dfs_size(u,-1); dfs_pairs(u,u,-1,0); }
  double F=0; for(int e=1;e<=N-2;e++) F+=hist[e]*powtab[e];
  double margin=F-(N-1);
  if(fixedmode){ if(margin<0) nbelow++; return; }
  if(margin<1e-7){ // candidat : resoudre F(alpha)=N-1 par dichotomie
    long double lo=0.5,hi=200; for(int it=0;it<200;it++){ long double m=(lo+hi)/2; if(Fval(m)>N-1) lo=m; else hi=m; }
    double a=(double)hi;
    if(a<best-1e-12){ best=a; settab(a); nbest=0; memcpy(bestpar[nbest++],p,N); }
    else if(fabs(a-best)<=1e-12){ if(nbest<64) memcpy(bestpar[nbest++],p,N); }
    nnear++;
  }
}
// ---- arbres libres : centroide unique ou bicentroide
static int part=0,nparts=1; static long topcount=0;
static void genF(int rem,int maxs,int maxi,int depth){
  if(rem==0){ build_from_stack(par,N); eval_tree(par); return; }
  for(int s=(rem<maxs?rem:maxs); s>=1; s--){
    int top=(s==maxs?maxi:cntR[s]-1);
    for(int i=top;i>=0;i--){
      if(depth==0){ if((topcount++)%nparts!=part) continue; }
      stS[stn]=s; stI[stn]=i; stn++; genF(rem-s,s,i,depth+1); stn--; }
  }
}
int main(int argc,char**argv){
  N=atoi(argv[1]); if(argc>3){part=atoi(argv[2]);nparts=atoi(argv[3]);}
  int h=(N-1)/2; int smax=(N%2==0)?N/2:h; if(smax<1)smax=1;
  make_rooted(smax);
  settab(1e3); best=1e9; // au depart, aucun arbre n'est candidat sauf marge negative ; on amorce ci-dessous
  settab(60.0);
  if(argc>4){ fixedmode=1; settab(atof(argv[4])); }
  stn=0; genF(N-1,h,cntR[h]-1,0);
  if(N%2==0){ int s=N/2; long c=0; // bicentroide : paire non ordonnee d'arbres enracines de taille n/2
    for(int i=0;i<cntR[s];i++) for(int j=0;j<=i;j++){ if((c++)%nparts!=part) continue;
      signed char *a=R[s]+(long)i*s,*b=R[s]+(long)j*s;
      par[0]=-1; for(int k=1;k<s;k++)par[k]=a[k]; par[s]=0; for(int k=1;k<s;k++)par[s+k]=b[k]+s;
      eval_tree(par); }
  }
  if(fixedmode){ printf("n=%d part=%d/%d arbres=%ld seuil=%s arbres_sous_le_seuil=%ld\n",N,part,nparts,ntrees,argv[4],nbelow); return 0; }
  printf("n=%d part=%d/%d arbres=%ld alpha=%.15f candidats=%ld nbest=%d\n",N,part,nparts,ntrees,best,nnear,nbest);
  for(int b=0;b<nbest;b++){ printf("  parents:"); for(int i=0;i<N;i++)printf(" %d",bestpar[b][i]); printf("\n"); }
  return 0;
}
