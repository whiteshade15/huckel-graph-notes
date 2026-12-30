// min exact de p+sum h(n_i) pour p<=a^2-1, n=a^3+1 ; pour p=a^2 nombre de multi-ensembles atteignant <=3a^2+2 ; et 5.1 sur g reelle
#include <bits/stdc++.h>
using namespace std; int h(int m){int s=0;while(s*s<4*m)s++;return s;}
int main(int c,char**v){int A0=atoi(v[1]),A1=atoi(v[2]); for(int a=A0;a<=A1;a++){int n=a*a*a+1; vector<int>F(n+1,1e9);vector<double>C(n+1,0);F[0]=0;C[0]=1;int best=1e9;string arg;
 for(int p=1;p<=a*a;p++){int hp=h(p);
  for(int k=p;k<=n;k++){int x=F[k-p]+hp; if(x<F[k]){F[k]=x;C[k]=C[k-p];} else if(x==F[k])C[k]=min(1e9,C[k]+C[k-p]);}
  if(p<a*a){ if(p+F[n]<best){best=p+F[n];arg="";} if(p+F[n]==best)arg+=" "+to_string(p);} }
 int full=a*a+F[n]; double cnt=C[n];
 // 5.1 : min sum g sur listes de q>=2 tailles dans [1,a^2-1], somme=1 mod a^2 (toute somme): plus court chemin mod a^2, 2 etats de q
 int M=a*a; vector<double>g(M);for(int x=1;x<M;x++)g[x]=2*sqrt(x)-2.0*x/a; vector<double>D(M,1e18),E; for(int x=1;x<M;x++)D[x]=g[x];
 // q=2 exact puis fermeture
 vector<double>T(M,1e18); double mn=1e18;
 if(a<=40){ for(int i=1;i<M;i++)for(int j=i;j<M;j++){int r=(i+j)%M;T[r]=min(T[r],g[i]+g[j]);} 
  for(int it=0;it<40;it++){bool ch=false; vector<double>U=T; for(int r=0;r<M;r++)for(int x=1;x<M;x++){double y=T[r]+g[x];int t=(r+x)%M;if(y<U[t]-1e-12){U[t]=y;ch=true;}} T=U; if(!ch)break;} mn=T[1];}
 printf("a=%d min(p<=a2-1)-(3a2+2)=%d p:%s | p=a2: exces=%d multi-ens=%.0f | min_{q>=2}Sg-g(1)=%.6f\n",a,best-(3*a*a+2),arg.size()>60?(arg.substr(0,60)+"..").c_str():arg.c_str(),full-(3*a*a+2),cnt,mn-(2-2.0/a));fflush(stdout);}}
