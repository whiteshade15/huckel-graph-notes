// fenetre w inseree dans la bande I+N+N^3 : gain d'amplitude. colonnes 0..2 entrantes (cap 1,1,2), 3..w+2 internes
#include <bits/stdc++.h>
using namespace std; int w; mt19937_64 R; const double PSI=1.4655712318767680; double in_[3],l_[3];
struct S{ array<array<char,28>,24> A; int out[3]; };
double score(const S&s){ static double a[24][25]; for(int i=0;i<w;i++){for(int j=0;j<w;j++)a[i][j]=s.A[i][j+3];double b=0;for(int j=0;j<3;j++)if(s.A[i][j])b-=in_[j];a[i][w]=b;}
 for(int k=0;k<w;k++){int p=k;for(int i=k+1;i<w;i++)if(fabs(a[i][k])>fabs(a[p][k]))p=i;if(fabs(a[p][k])<1e-7)return -99;if(p!=k)for(int j=k;j<=w;j++)swap(a[p][j],a[k][j]);
  for(int i=0;i<w;i++)if(i!=k&&a[i][k]!=0){double f=a[i][k]/a[k][k];for(int j=k;j<=w;j++)a[i][j]-=f*a[k][j];}}
 double A=0;for(int t=0;t<3;t++){int c=s.out[t];double x=c<3?in_[c]:a[c-3][w]/a[c-3][c-3];A+=l_[t]*x;}
 A=fabs(A);return A<1e-12?-9:log(A);}
int main(int c,char**v){w=atoi(v[1]);R.seed(atoi(v[2]));double T=atof(v[3]);
 for(int j=0;j<3;j++)in_[j]=pow(PSI,j)*(j%2?-1:1); // x_{-3},x_{-2},x_{-1}
 // vecteur gauche: l3 x_-3 + l2 x_-2 + l1 x_-1 ; l1=1, y_n=y_{n-1}+y_{n-3}: l1'=.. l*M=-psi*l
 // (x-1,x-2,x-3)->(-(x-1+x-3),x-1,x-2): -l1+l2=-psi l1 ; l3=-psi l2 ; -l1=-psi l3
 double l1=1,l2=l1*(1-PSI),l3=-PSI*l2; l_[0]=l3;l_[1]=l2;l_[2]=l1; assert(fabs(-l1+PSI*l3)<1e-9);
 double base=log(fabs(l3*in_[0]+l2*in_[1]+l1*in_[2]))+w*log(PSI); int NC=w+3; double gb=-9;S GB;
 auto t0=chrono::steady_clock::now();auto el=[&]{return chrono::duration<double>(chrono::steady_clock::now()-t0).count();};
 while(el()<T){S s;for(auto&r:s.A)r.fill(0);for(int i=0;i<w;i++){s.A[i][i+3]=1;s.A[i][i+2]=1;s.A[i][i]=1;}for(int t=0;t<3;t++)s.out[t]=w+t; double cur=score(s)-base; if(gb<-5)printf("w=%d base gain %.6f\n",w,exp(cur));
  int N=200000;double T0=0.15+0.3*(R()%100)/100.;
  for(int it=0;it<N;it++){double te=T0*(1-it/(double)N)+0.004;S n=s;int k=1+R()%3;bool ok=true;
   for(int z=0;z<k;z++){ if(R()%8==0){int a=R()%3,b=R()%3;if(R()%2)swap(n.out[a],n.out[b]);else n.out[a]=R()%NC;continue;}
    int i=R()%w,j=R()%NC;n.A[i][j]^=1; if(R()%3){int i2=R()%w;if(i2!=i&&n.A[i2][j]==n.A[i][j])n.A[i2][j]^=1;} if(R()%3){int j2=R()%NC;if(j2!=j&&n.A[i][j2]==n.A[i][j])n.A[i][j2]^=1;} }
   for(int i=0;i<w&&ok;i++){int d=0;for(int j=0;j<NC;j++)d+=n.A[i][j];if(d>3)ok=false;} 
   for(int j=0;j<NC&&ok;j++){int d=0;for(int i=0;i<w;i++)d+=n.A[i][j];for(int t=0;t<3;t++)if(n.out[t]==j)d+=t==2?2:1;int cap=j<2?1:j==2?2:3;if(d>cap)ok=false;}
   if(!ok)continue; double x=score(n);if(x<-50)continue;x-=base; if(x>=cur||exp((x-cur)/te)*4294967296.0>(R()&0xffffffff)){s=n;cur=x;if(x>gb+1e-9){gb=x;GB=s;}}}}
 printf("w=%d gain max=%.9f taux equiv=%.6f out=%d,%d,%d ",w,exp(gb),PSI*exp(gb/w),GB.out[0],GB.out[1],GB.out[2]);for(int i=0;i<w;i++){for(int j=0;j<NC;j++)putchar('0'+GB.A[i][j]);putchar(' ');}puts("");}
