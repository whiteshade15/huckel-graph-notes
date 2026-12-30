// Toutes les matrices 0/1 m x m inversibles, lignes et colonnes de somme <=3 (a permutation des lignes pres).
// Maximum de ||B^-1||_2 ; ecart minimal = 2/||B^-1||_2. Usage: ./enum_general m
#include <bits/stdc++.h>
using namespace std; int m; vector<int> S; int row[8],col[8]; double best=0,bestU=0; int BR[8],BU[8]; long long cnt=0,ns=0;
long long perm(const int*r,int i,int used){if(i==m)return 1;long long t=0;for(int j=0;j<m;j++)if(r[i]>>j&1&&!(used>>j&1))t+=perm(r,i+1,used|1<<j);return t;}
void eval(){cnt++; double a[8][16];for(int i=0;i<m;i++)for(int j=0;j<m;j++){a[i][j]=row[i]>>j&1;a[i][j+m]=i==j;}
 for(int k=0;k<m;k++){int p=k;for(int i=k+1;i<m;i++)if(fabs(a[i][k])>fabs(a[p][k]))p=i;if(fabs(a[p][k])<1e-9)return;if(p!=k)for(int j=0;j<2*m;j++)swap(a[p][j],a[k][j]);
  double v=1/a[k][k];for(int j=0;j<2*m;j++)a[k][j]*=v;for(int i=0;i<m;i++)if(i!=k){double f=a[i][k];if(f!=0)for(int j=0;j<2*m;j++)a[i][j]-=f*a[k][j];}}
 ns++; double fr=0;for(int i=0;i<m;i++)for(int j=0;j<m;j++)fr+=a[i][j+m]*a[i][j+m]; if(fr<=bestU*bestU-1e-9)return;
 double x[8],y[8];double n=0;for(int i=0;i<m;i++)x[i]=1+0.37*i-0.05*i*i;
 for(int it=0;it<300;it++){for(int i=0;i<m;i++){y[i]=0;for(int j=0;j<m;j++)y[i]+=a[i][j+m]*x[j];}n=0;for(int i=0;i<m;i++)n+=y[i]*y[i];n=sqrt(n);double t=0;for(int j=0;j<m;j++){x[j]=0;for(int i=0;i<m;i++)x[j]+=a[i][j+m]*y[i];t+=x[j]*x[j];}t=sqrt(t);for(int j=0;j<m;j++)x[j]/=t;n=sqrt(t);}
 if(n>best+1e-9){best=n;memcpy(BR,row,sizeof row);} if(n>bestU+1e-9&&perm(row,0,0)==1){bestU=n;memcpy(BU,row,sizeof row);} }
void rec(int i,int k){if(i==m){eval();return;}for(;k<(int)S.size();k++){int s=S[k];bool ok=true;for(int j=0;j<m;j++)if(s>>j&1&&col[j]==3)ok=false;if(!ok)continue;
 for(int j=0;j<m;j++)col[j]+=s>>j&1;row[i]=s;rec(i+1,k);for(int j=0;j<m;j++)col[j]-=s>>j&1;}}
int main(int c,char**v){m=atoi(v[1]);for(int s=1;s<1<<m;s++)if(__builtin_popcount(s)<=3)S.push_back(s);rec(0,0);
 printf("m=%d n=%d matrices=%lld inversibles=%lld norme_max=%.9f ecart_min=%.9f det/perm: perm=%lld | Kekule unique: norme=%.9f ecart=%.9f\n",m,2*m,cnt,ns,best,2/best,perm(BR,0,0),bestU,2/bestU);
 for(int i=0;i<m;i++){for(int j=0;j<m;j++)putchar('0'+(BR[i]>>j&1));putchar(' ');}puts("");}
