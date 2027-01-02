/* coeurs.c : lit des coeurs H (graph6, connexes, degré min >= 2) ; pour chaque
   nombre T de sommets d'arbres pendants (0..Tmax), décide s'il existe G = H + arbres
   avec W(L(G)) = W(G).  Réduction (voir la note) :
     Delta = (W(L(H)) - W(H)) - C(T+1,2) + sum_v t_v A_v + lam * X,
     A_v = B_v - (nH - 1) - sigma(v),  B_v = sum_{ab in E(H)} (min(d(v,a),d(v,b)) + 1),
     X entier quelconque dans [0, sum_v C(t_v,2)]  (sommes de profondeurs réalisables).
   On cherche Delta = 0.  Programmation dynamique sur (T, S = sum t_v A_v) -> max sum C(t_v,2).
   Usage : ./coeurs lam Nmax < coeurs.g6   ; écrit « n nH T S X graph6 » pour chaque solution
   (une ligne par couple (coeur, T, S) réalisable, X = valeur requise). */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define MAXN 40
#define SOFF 20000
#define SW (2*SOFF+1)
static long long best[2][64][SW]; /* max sum C(t,2), -1 si inaccessible */
int main(int argc,char**argv){
  int lam=atoi(argv[1]), Nmax=atoi(argv[2]);
  char line[1024]; int adj[MAXN][MAXN], d[MAXN][MAXN], eu[MAXN*MAXN], ev[MAXN*MAXN];
  long long cores=0, sols=0; int minN=1000;
  while(fgets(line,sizeof line,stdin)){
    char*p=line; if(*p=='>'||*p=='\n')continue;
    int n=*p++-63; memset(adj,0,sizeof adj); int bits=0,val=0;
    for(int j=1;j<n;j++)for(int i=0;i<j;i++){ if(!bits){val=*p++-63;bits=6;} bits--; if((val>>bits)&1)adj[i][j]=adj[j][i]=1; }
    int m=0; for(int j=1;j<n;j++)for(int i=0;i<j;i++) if(adj[i][j]){eu[m]=i;ev[m]=j;m++;}
    if(m-n+1!=lam){fprintf(stderr,"lambda incorrect\n");return 1;}
    for(int s=0;s<n;s++){int q[MAXN],h=0,t=0;for(int i=0;i<n;i++)d[s][i]=-1;d[s][s]=0;q[t++]=s;
      while(h<t){int u=q[h++];for(int v=0;v<n;v++)if(adj[u][v]&&d[s][v]<0){d[s][v]=d[s][u]+1;q[t++]=v;}}
      if(t<n){fprintf(stderr,"non connexe\n");return 1;}}
    for(int v=0;v<n;v++){int dg=0;for(int u=0;u<n;u++)dg+=adj[v][u]; if(dg<2){fprintf(stderr,"degre<2\n");return 1;}}
    cores++;
    long long WH=0,WLH=0; for(int i=0;i<n;i++)for(int j=i+1;j<n;j++)WH+=d[i][j];
    for(int e=0;e<m;e++)for(int f=e+1;f<m;f++){int a=eu[e],b=ev[e],c=eu[f],dd=ev[f];
      int x=d[a][c]; if(d[a][dd]<x)x=d[a][dd]; if(d[b][c]<x)x=d[b][c]; if(d[b][dd]<x)x=d[b][dd]; WLH+=x+1;}
    long long A[MAXN];
    for(int v=0;v<n;v++){long long B=0,sig=0; for(int e=0;e<m;e++){int x=d[v][eu[e]]; if(d[v][ev[e]]<x)x=d[v][ev[e]]; B+=x+1;}
      for(int u=0;u<n;u++) sig+=d[v][u]; A[v]=B-(n-1)-sig;}
    int Tmax=Nmax-n; if(Tmax<0)continue; if(Tmax>63){fprintf(stderr,"Tmax > 63\n");return 1;}
    /* DP, avec bornes dynamiques lo..hi sur l'indice de S */
    int cur=0, lo=SOFF, hi=SOFF;
    for(int T=0;T<=Tmax;T++)for(int s=lo;s<=hi;s++)best[cur][T][s]=-1;
    best[cur][0][SOFF]=0;
    for(int v=0;v<n;v++){int nx=1-cur;
      long long nlo=lo+(A[v]<0?(long long)Tmax*A[v]:0), nhi=hi+(A[v]>0?(long long)Tmax*A[v]:0);
      if(nlo<0||nhi>=SW){fprintf(stderr,"S hors bornes\n");return 1;}
      for(int T=0;T<=Tmax;T++)for(long long s=nlo;s<=nhi;s++)best[nx][T][s]=-1;
      for(int T=0;T<=Tmax;T++)for(int s=lo;s<=hi;s++){long long b=best[cur][T][s]; if(b<0)continue;
        for(int t=0;T+t<=Tmax;t++){long long S=s+(long long)t*A[v];
          long long nb=b+(long long)t*(t-1)/2; if(nb>best[nx][T+t][S])best[nx][T+t][S]=nb;}}
      cur=nx; lo=(int)nlo; hi=(int)nhi;}
    for(int T=0;T<=Tmax;T++)for(int s=lo;s<=hi;s++){long long b=best[cur][T][s]; if(b<0)continue;
      long long S=s-SOFF; long long K=(long long)T*(T+1)/2-(WLH-WH)-S;  /* = lam*X */
      if(K<0||K%lam)continue; long long X=K/lam; if(X>b)continue;
      sols++; if(n+T<minN)minN=n+T; line[strcspn(line,"\n")]=0;
      printf("%d %d %d %lld %lld %s\n",n+T,n,T,S,X,line);}
  }
  fprintf(stderr,"coeurs %lld solutions %lld nmin %d\n",cores,sols,minN);
  return 0;
}
