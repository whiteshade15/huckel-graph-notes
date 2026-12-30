#include <bits/stdc++.h>
using namespace std; int s; mt19937_64 R; const int W=32; struct St{double X[W][W];char B[W][W];int r[W],c[W];};
static double tmp1[W],tmp2[W];
bool flip(St&t,int i,int j){double d=t.B[i][j]?-1:1;double den=1+d*t.X[j][i];if(fabs(den)<1e-6)return false;double f=d/den;for(int a=0;a<s;a++)tmp1[a]=t.X[a][i]*f;for(int b=0;b<s;b++)tmp2[b]=t.X[j][b];
 for(int a=0;a<s;a++)if(tmp1[a]!=0)for(int b=0;b<s;b++)t.X[a][b]-=tmp1[a]*tmp2[b];int e=t.B[i][j]?-1:1;t.B[i][j]^=1;t.r[i]+=e;t.c[j]+=e;return true;}
double nrm(const St&t){double q=0;for(int a=0;a<s;a++)for(int b=0;b<s;b++)q+=t.X[a][b]*t.X[a][b];return .5*log(q);}
bool reinv(St&t){static double a[W][2*W];for(int i=0;i<s;i++)for(int j=0;j<s;j++){a[i][j]=t.B[i][j];a[i][j+s]=i==j;}for(int k=0;k<s;k++){int p=k;for(int i=k+1;i<s;i++)if(fabs(a[i][k])>fabs(a[p][k]))p=i;if(fabs(a[p][k])<1e-7)return false;if(p!=k)for(int j=0;j<2*s;j++)swap(a[p][j],a[k][j]);double v=1/a[k][k];for(int j=k;j<2*s;j++)a[k][j]*=v;for(int i=0;i<s;i++)if(i!=k&&a[i][k]!=0){double f=a[i][k];for(int j=k;j<2*s;j++)a[i][j]-=f*a[k][j];}}for(int i=0;i<s;i++)for(int j=0;j<s;j++)t.X[i][j]=a[i][j+s];return true;}
int main(int c,char**v){s=atoi(v[1]);R.seed(atoi(v[2]));double T=atof(v[3]);long N=atol(v[4]);double gb=-9;St GB;auto t0=chrono::steady_clock::now();auto el=[&]{return chrono::duration<double>(chrono::steady_clock::now()-t0).count();};int runs=0,hits=0;
 while(el()<T){runs++;St S{};for(int i=0;i<s;i++){S.B[i][i]=1;S.r[i]=S.c[i]=1;}reinv(S);double cur=nrm(S),lb=cur;
  for(long it=0;it<N;it++){double te=0.4*pow(0.02,it/(double)N);St n=S;bool ok=true;int mv=R()%3;
   int i=R()%s,j=R()%s;
   if(mv<2){ // bascule avec echange
    if(!n.B[i][j]){ if(n.r[i]==3){int k=R()%3,x=0;for(;;x++)if(n.B[i][x]&&k--==0)break;ok=flip(n,i,x);int y=-1;if(ok&&R()%2){y=R()%s;} (void)y;
        if(ok&&n.c[j]==3){int k2=R()%3,y2=0;for(;;y2++)if(n.B[y2][j]&&k2--==0)break; if(!n.B[y2][x]&&n.c[x]<3&&R()%4)ok=flip(n,y2,x); ok=ok&&flip(n,y2,j);} }
      else if(n.c[j]==3){int k2=R()%3,y2=0;for(;;y2++)if(n.B[y2][j]&&k2--==0)break;ok=flip(n,y2,j);} 
      ok=ok&&flip(n,i,j);} else ok=flip(n,i,j);
   } else {int a=R()%s,b=R()%s; if(a==i||b==j)continue; if(n.B[i][j]&&n.B[a][b]&&!n.B[i][b]&&!n.B[a][j]){ok=flip(n,i,b)&&flip(n,a,j)&&flip(n,i,j)&&flip(n,a,b);}else continue;}
   if(!ok)continue; double x=nrm(n);if(!(x<60))continue; if(x>=cur||exp((x-cur)/te)*4294967296.0>(R()&0xffffffff)){S=n;cur=x;if(R()%50==0){if(!reinv(S))break;cur=nrm(S);} if(x>gb+1e-7){St q=S;if(reinv(q)&&fabs(nrm(q)-x)<1e-5){gb=x;GB=q;hits=0;}} lb=cur;}}
  if(fabs(lb-gb)<1e-6)hits++;}
 // determinant et norme G_m
 static double a[W][W];double det=1;for(int i=0;i<s;i++)for(int j=0;j<s;j++)a[i][j]=GB.B[i][j];for(int k=0;k<s;k++){int p=k;for(int i=k+1;i<s;i++)if(fabs(a[i][k])>fabs(a[p][k]))p=i;if(p!=k){for(int j=0;j<s;j++)swap(a[p][j],a[k][j]);det=-det;}det*=a[k][k];for(int i=k+1;i<s;i++){double f=a[i][k]/a[k][k];for(int j=k;j<s;j++)a[i][j]-=f*a[k][j];}}
 St G{};for(int i=0;i<s;i++)for(int j=0;j<s;j++)G.B[i][j]=(i-j==0||i-j==1||i-j==3);reinv(G);
 printf("m=%d frob=%.4f rapport/G=%.4f det=%.0f runs=%d hits=%d ",s,exp(gb),exp(gb-nrm(G)),det,runs,hits);for(int i=0;i<s;i++){for(int j=0;j<s;j++)putchar('0'+GB.B[i][j]);putchar(' ');}puts("");}
