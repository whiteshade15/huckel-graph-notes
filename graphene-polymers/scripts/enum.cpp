// honeycomb as brick wall: (x,y) adj (x±1,y), and (x,y+1) if x+y even, (x,y-1) if odd
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <algorithm>
const int S=160; static char occ[S*S]; int N; int W[80],P[80]; int path[80];
inline int nb(int v,int k){ if(k==0)return v+1; if(k==1)return v-1; int x=v%S,y=v/S; return ((x+y)&1)?v-S:v+S;}
void rec(int v,int len,int c){ // c contacts
  W[len]=std::max(W[len],c);
  if(len>=6){ int o=path[0]; for(int k=0;k<3;k++) if(nb(v,k)==o) P[len]=std::max(P[len],c-1);} 
  if(len==N) return;
  // borne: chaque sommet ajoute au plus 2 contacts en tout, moyenne 1/2 : pas d'elagage
  for(int k=0;k<3;k++){int w=nb(v,k); if(occ[w])continue; int d=-1; for(int j=0;j<3;j++) d+=occ[nb(w,j)];
    occ[w]=1;path[len]=w;rec(w,len+1,c+d);occ[w]=0;}
}
int main(int a,char**b){N=atoi(b[1]);memset(W,-1,sizeof W);memset(P,-1,sizeof P);int o=S/2*S+S/2;occ[o]=1;path[0]=o;occ[o+1]=1;path[1]=o+1;W[1]=0;rec(o+1,2,0);
 for(int n=1;n<=N;n++)printf("%d %d %d\n",n,W[n],P[n]);}
