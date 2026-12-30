// chaine periodique : max rho(B^-1 L)^(1/s), B,L 0/1 disjoints, degre total<=3
#include <bits/stdc++.h>
using namespace std; int s; mt19937_64 R; typedef array<array<signed char,24>,24> M; // 0 rien,1 B,2 L
double score(const M&B){ static double a[24][48],p[24][24],q[24][24]; for(int i=0;i<s;i++)for(int j=0;j<s;j++){a[i][j]=B[i][j]==1;a[i][j+s]=B[i][j]==2;}
 for(int k=0;k<s;k++){int e=k;for(int i=k+1;i<s;i++)if(fabs(a[i][k])>fabs(a[e][k]))e=i; if(fabs(a[e][k])<1e-7)return -99; if(e!=k)for(int j=0;j<2*s;j++)swap(a[e][j],a[k][j]);
  double v=1/a[k][k];for(int j=k;j<2*s;j++)a[k][j]*=v; for(int i=0;i<s;i++)if(i!=k&&a[i][k]!=0){double f=a[i][k];for(int j=k;j<2*s;j++)a[i][j]-=f*a[k][j];}}
 double lg=0,w=1; for(int i=0;i<s;i++)for(int j=0;j<s;j++)p[i][j]=a[i][j+s];
 for(int it=0;it<=9;it++){double t=0;for(int i=0;i<s;i++)for(int j=0;j<s;j++)t+=p[i][j]*p[i][j];t=sqrt(t);if(t<1e-9)return -9;lg+=w*log(t);double u=1/t;for(int i=0;i<s;i++)for(int j=0;j<s;j++)p[i][j]*=u;if(it==9)break;
  for(int i=0;i<s;i++){for(int j=0;j<s;j++)q[i][j]=0;for(int k=0;k<s;k++)if(p[i][k]!=0)for(int j=0;j<s;j++)q[i][j]+=p[i][k]*p[k][j];}memcpy(p,q,sizeof p);w/=2;}
 return lg/s;}
int main(int c,char**v){s=atoi(v[1]);R.seed(atoi(v[2]));double T=atof(v[3]);double gb=-9;M GB{};auto t0=chrono::steady_clock::now();
 auto el=[&]{return chrono::duration<double>(chrono::steady_clock::now()-t0).count();};
 while(el()<T){M B{};vector<int>r(s,1),q(s,1);for(int i=0;i<s;i++)B[i][i]=1; double cur=score(B);int N=30000;
  for(int it=0;it<N;it++){double te=(0.25*(1-it/(double)N)+0.005)/s;M C=B;auto r2=r,q2=q;int k=1+R()%3;
   for(int z=0;z<k;z++){int i=R()%s,j=R()%s; if(C[i][j]){if(R()%2)C[i][j]=3-C[i][j];else{C[i][j]=0;r2[i]--;q2[j]--;}}else{
     if(r2[i]>=3){vector<int>w;for(int x=0;x<s;x++)if(C[i][x])w.push_back(x);int x=w[R()%w.size()];C[i][x]=0;r2[i]--;q2[x]--;}
     if(q2[j]>=3){vector<int>w;for(int x=0;x<s;x++)if(C[x][j])w.push_back(x);int x=w[R()%w.size()];C[x][j]=0;r2[x]--;q2[j]--;}
     C[i][j]=1+R()%2;r2[i]++;q2[j]++;}}
   double n=score(C);if(n<-50)continue; if(n>=cur||exp((n-cur)/te)*4294967296.0>(R()&0xffffffff)){B=C;r=r2;q=q2;cur=n;if(n>gb+1e-7){gb=n;GB=B;}}}}
 printf("s=%d best rate=%.6f ",s,exp(gb));for(int i=0;i<s;i++){for(int j=0;j<s;j++)putchar('0'+GB[i][j]);putchar(' ');}puts("");}
