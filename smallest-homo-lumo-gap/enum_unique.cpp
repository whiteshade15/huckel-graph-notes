// Enumere TOUTES les matrices B triangulaires inferieures 0/1, diagonale 1, au plus 2 autres 1 par ligne (colonnes libres).
// Verifie |B^-1|_{ij} <= a_{i-j+1} (entiers exacts) et compte les cas d'egalite partout. Usage: ./enum_unique m
#include <bits/stdc++.h>
using namespace std; int m; long long a[40],X[12][12],tot=0,bad=0,eq=0;
void rec(int i,bool full){ if(i==m){tot++;eq+=full;return;}
 for(int p=-1;p<i;p++)for(int q=-1;q<=p;q++){ if(q==p&&p>=0)continue; // q<p ou (-1,-1)
  bool f=full; for(int j=0;j<=i;j++){long long v=(i==j);if(p>=0)v-=X[p][j];if(q>=0)v-=X[q][j];X[i][j]=v;if(llabs(v)>a[i-j+1])bad++;if(llabs(v)!=a[i-j+1])f=false;}
  rec(i+1,f);} }
int main(int c,char**v){m=atoi(v[1]);a[1]=a[2]=a[3]=1;for(int i=4;i<40;i++)a[i]=a[i-1]+a[i-3];memset(X,0,sizeof X);rec(0,true);
 printf("m=%d matrices=%lld violations=%lld egalite_partout=%lld\n",m,tot,bad,eq);}
