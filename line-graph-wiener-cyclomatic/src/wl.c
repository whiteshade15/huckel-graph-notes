/* wl.c : lit des graphes au format graph6 sur l'entrée standard,
   écrit ceux dont W(L(G)) = W(G) (ligne graph6 + n, m, W).
   W(L(G)) : pour deux arêtes distinctes ab, cd, d_L = min(d(a,c),d(a,d),d(b,c),d(b,d)) + 1.
   Usage : geng -c n m:m | ./wl      (compte aussi les graphes lus, sur stderr) */
#include <stdio.h>
#include <string.h>
#include <stdlib.h>
#define MAXN 32
int main(void){
  static char line[1024]; int adj[MAXN][MAXN], d[MAXN][MAXN], eu[MAXN*MAXN], ev[MAXN*MAXN];
  long long count=0, hits=0;
  while(fgets(line,sizeof line,stdin)){
    char *p=line; if(*p=='>'||*p=='\n') continue;
    int n=*p++-63; if(n>=MAXN){fprintf(stderr,"n trop grand\n");return 1;}
    memset(adj,0,sizeof adj);
    int k=0,bits=0,val=0;
    for(int j=1;j<n;j++) for(int i=0;i<j;i++){
      if(bits==0){val=*p++-63;bits=6;}
      bits--; if((val>>bits)&1){adj[i][j]=adj[j][i]=1;}
    }
    int m=0; for(int j=1;j<n;j++) for(int i=0;i<j;i++) if(adj[i][j]){eu[m]=i;ev[m]=j;m++;}
    /* BFS */
    long long W=0; int conn=1;
    for(int s=0;s<n;s++){int q[MAXN],h=0,t=0; for(int i=0;i<n;i++)d[s][i]=-1; d[s][s]=0;q[t++]=s;
      while(h<t){int u=q[h++]; for(int v=0;v<n;v++) if(adj[u][v]&&d[s][v]<0){d[s][v]=d[s][u]+1;q[t++]=v;}}
      if(t<n) conn=0; }
    count++;
    if(!conn) continue;
    for(int i=0;i<n;i++)for(int j=i+1;j<n;j++) W+=d[i][j];
    long long WL=0;
    for(int e=0;e<m;e++) for(int f=e+1;f<m;f++){
      int a=eu[e],b=ev[e],c=eu[f],dd=ev[f];
      int x=d[a][c]; if(d[a][dd]<x)x=d[a][dd]; if(d[b][c]<x)x=d[b][c]; if(d[b][dd]<x)x=d[b][dd];
      WL+=x+1; if(WL>W) break;   /* arrêt précoce : la somme ne fait que croître */
      (void)k;
    }
    if(WL==W){ hits++; line[strcspn(line,"\n")]=0; printf("%s %d %d %lld\n",line,n,m,W); }
  }
  fprintf(stderr,"lus %lld egalites %lld\n",count,hits);
  return 0;
}
