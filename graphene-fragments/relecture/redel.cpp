// Redelmeier : polyiamants fixes, connexes par aretes, histogramme (n, perimetre), trous compris.
#include <bits/stdc++.h>
using namespace std; typedef unsigned long long u;
int M; const int S=64; // cellule (x,y,o): o=0 haut, o=1 bas ; U(x,y)~D(x,y),D(x-1,y),D(x,y-1)
static unsigned char st[S*S*2]; u h[40][60];
int id(int x,int y,int o){return ((y*S)+x)*2+o;}
void nb(int c,int*r){int o=c&1,b=c>>1,x=b%S,y=b/S; if(!o){r[0]=id(x,y,1);r[1]=id(x-1,y,1);r[2]=id(x,y-1,1);}else{r[0]=id(x,y,0);r[1]=id(x+1,y,0);r[2]=id(x,y+1,0);}}
static int NB[S*S*2][3]; static bool occ[S*S*2]; int root;
void rec(vector<int>&U,size_t f,int n,int p){
  // choisir parmi U[f..]
  for(size_t i=f;i<U.size();i++){int c=U[i]; int e=0; for(int k=0;k<3;k++) e+=occ[NB[c][k]];
    int p2=p+3-2*e; h[n+1][p2]++;
    if(n+1<M){occ[c]=1; size_t s=U.size(); for(int k=0;k<3;k++){int d=NB[c][k]; if(d>root&&!st[d]){st[d]=1;U.push_back(d);}}
      rec(U,i+1,n+1,p2); while(U.size()>s){st[U.back()]=0;U.pop_back();} occ[c]=0;}
  }}
int main(int a,char**v){M=atoi(v[1]); for(int y=1;y<S-1;y++)for(int x=1;x<S-1;x++)for(int o=0;o<2;o++)nb(id(x,y,o),NB[id(x,y,o)]);
 // racine = plus petite cellule dans l'ordre id ; deux orientations possibles
 for(int o=0;o<2;o++){root=id(S/2,2,o); vector<int>U{root}; st[root]=1; rec(U,0,0,0); st[root]=0;}
 for(int n=1;n<=M;n++){u t=0;int m=0;for(int p=0;p<60;p++){t+=h[n][p]; if(!m&&h[n][p])m=p;} printf("%d total %llu pmin %d c %llu\n",n,t,m,h[n][m]);}}
