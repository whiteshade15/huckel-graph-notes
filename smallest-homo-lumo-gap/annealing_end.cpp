// extremite gauche optimale de la bande : w lignes/colonnes libres puis bande infinie. rapport d'amplitude L (norme l2) / bande nue
#include <bits/stdc++.h>
using namespace std; int w; mt19937_64 R; const double P=1.4655712318767680; double l_[3];
struct S{ array<array<char,24>,24> A; int out[3]; }; // out[2]: cap 2 (x_{-1})
double score(const S&s){ static double a[24][25]; // resoudre W^T u = c, c = sum l_t e_out ; A_r = u_r
 for(int i=0;i<w;i++){for(int j=0;j<w;j++)a[i][j]=s.A[j][i];a[i][w]=0;}for(int t=0;t<3;t++)if(s.out[t]>=0)a[s.out[t]][w]+=l_[t];
 for(int k=0;k<w;k++){int p=k;for(int i=k+1;i<w;i++)if(fabs(a[i][k])>fabs(a[p][k]))p=i;if(fabs(a[p][k])<1e-7)return -99;if(p!=k)for(int j=k;j<=w;j++)swap(a[p][j],a[k][j]);
  for(int i=0;i<w;i++)if(i!=k&&a[i][k]!=0){double f=a[i][k]/a[k][k];for(int j=k;j<=w;j++)a[i][j]-=f*a[k][j];}}
 double q=0;for(int k=0;k<w;k++){double u=a[k][w]/a[k][k];q+=u*u;} return 0.5*log((q+1/(P*P-1))*pow(P,-2*w)*(P*P-1));}
int main(int c,char**v){w=atoi(v[1]);R.seed(atoi(v[2]));double T=atof(v[3]); l_[2]=1;l_[1]=1-P;l_[0]=-P*l_[1];
 double gb=-9;S GB;auto t0=chrono::steady_clock::now();auto el=[&]{return chrono::duration<double>(chrono::steady_clock::now()-t0).count();};
 while(el()<T){S s;for(auto&r:s.A)r.fill(0);for(int i=0;i<w;i++){s.A[i][i]=1;if(i)s.A[i][i-1]=1;if(i>2)s.A[i][i-3]=1;}for(int t=0;t<3;t++)s.out[t]=w-3+t;double cur=score(s);
  int N=150000;double T0=0.1+0.3*(R()%100)/100.;
  for(int it=0;it<N;it++){double te=T0*(1-it/(double)N)+0.004;S n=s;int k=1+R()%3;bool ok=true;
   for(int z=0;z<k;z++){ if(R()%8==0){int a=R()%3,b=R()%3;if(R()%2)swap(n.out[a],n.out[b]);else n.out[a]=R()%w;continue;}
    int i=R()%w,j=R()%w;n.A[i][j]^=1; if(R()%3){int i2=R()%w;if(i2!=i&&n.A[i2][j]==n.A[i][j])n.A[i2][j]^=1;} if(R()%3){int j2=R()%w;if(j2!=j&&n.A[i][j2]==n.A[i][j])n.A[i][j2]^=1;} }
   for(int i=0;i<w&&ok;i++){int d=0;for(int j=0;j<w;j++)d+=n.A[i][j];if(d>3)ok=false;} 
   for(int j=0;j<w&&ok;j++){int d=0;for(int i=0;i<w;i++)d+=n.A[i][j];for(int t=0;t<3;t++)if(n.out[t]==j)d+=t==2?2:1;if(d>3)ok=false;}
   if(!ok)continue;double x=score(n);if(x<-50)continue;if(x>=cur||exp((x-cur)/te)*4294967296.0>(R()&0xffffffff)){s=n;cur=x;if(x>gb+1e-9){gb=x;GB=s;}}}}
 printf("w=%d L=%.6f L^2=%.6f out=%d,%d,%d ",w,exp(gb),exp(2*gb),GB.out[0],GB.out[1],GB.out[2]);for(int i=0;i<w;i++){for(int j=0;j<w;j++)putchar('0'+GB.A[i][j]);putchar(' ');}puts("");}
