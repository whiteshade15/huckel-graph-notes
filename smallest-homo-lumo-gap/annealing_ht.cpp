// hauteur primitive du noyau d'une matrice (m-1) x m, 0/1, lignes et colonnes <=3 : max|x| / (hauteur de G)
#include <bits/stdc++.h>
using namespace std; typedef long long L; int m; mt19937_64 R; static L xs[40];
struct S{char A[32][32];int r[32],c[32];};
double score(const S&s){ static L a[32][32];int n=m-1;for(int i=0;i<n;i++)for(int j=0;j<m;j++)a[i][j]=s.A[i][j]; L pv=1;static int piv[32];static bool us[32];memset(us,0,sizeof us);
 for(int k=0;k<n;k++){int q=-1,row=-1;for(int i=k;i<n&&q<0;i++)for(int j=0;j<m;j++)if(!us[j]&&a[i][j]){if(q<0||llabs(a[i][j])<llabs(a[row][q])){q=j;row=i;}}if(q<0)return -99;if(row!=k)for(int j=0;j<m;j++)swap(a[row][j],a[k][j]);us[q]=true;piv[k]=q;L p=a[k][q];
  for(int i=0;i<n;i++)if(i!=k){L f=a[i][q];for(int j=0;j<m;j++)a[i][j]=(L)(((__int128)p*a[i][j]-(__int128)f*a[k][j])/pv);} pv=p;}
 int fr=0;for(int j=0;j<m;j++)if(!us[j])fr=j; xs[fr]=pv;L g=llabs(pv);for(int k=0;k<n;k++){xs[piv[k]]=-a[k][fr];g=__gcd(g,llabs(a[k][fr]));}
 L mx=0;for(int j=0;j<m;j++){xs[j]/=g;mx=max(mx,(L)llabs(xs[j]));}double q=0;for(int j=0;j<m;j++)q+=(double)xs[j]*xs[j];return .5*log(q);}
int main(int c,char**v){m=atoi(v[1]);R.seed(atoi(v[2]));double T=atof(v[3]);long N=atol(v[4]);vector<double>A(m+3,1);for(int i=4;i<=m;i++)A[i]=A[i-1]+A[i-3];double q=0;for(int i=1;i<=m;i++)q+=A[i]*A[i];double base=.5*log(q);
 double gb=-99;S GB;vector<L>gx;auto t0=chrono::steady_clock::now();auto el=[&]{return chrono::duration<double>(chrono::steady_clock::now()-t0).count();};int runs=0;
 while(el()<T){runs++;S s{};for(int i=0;i<m-1;i++){s.A[i][i]=s.A[i][i+1]=1;s.r[i]=2;s.c[i]++;s.c[i+1]++;}double cur=score(s);
  for(long it=0;it<N&&el()<T;it++){double te=.4*pow(.03,it/(double)N);S n=s;auto set=[&](int i,int j){int e=n.A[i][j]?-1:1;n.A[i][j]^=1;n.r[i]+=e;n.c[j]+=e;};
   int i=R()%(m-1),j=R()%m;if(R()%3==0){int a=R()%(m-1),b=R()%m;if(!(n.A[i][j]&&n.A[a][b]&&!n.A[i][b]&&!n.A[a][j]))continue;set(i,j);set(a,b);set(i,b);set(a,j);}
   else if(n.A[i][j])set(i,j);else{int x=-1,y=-1;if(n.r[i]==3){int k=R()%3;for(x=0;;x++)if(n.A[i][x]&&k--==0)break;set(i,x);}if(n.c[j]==3){int k=R()%3;for(y=0;;y++)if(n.A[y][j]&&k--==0)break;set(y,j);if(x>=0&&!n.A[y][x]&&R()%4)set(y,x);}set(i,j);}
   double z=score(n);if(z<-50)continue;if(z>=cur||exp((z-cur)/te)*4294967296.0>(R()&0xffffffff)){s=n;cur=z;if(z>gb+1e-9){gb=z;GB=s;score(s);gx.assign(xs,xs+m);}}}}
 printf("m=%d hauteur=%.2f rapport/G=%.4f runs=%d x=",m,exp(gb),exp(gb-base),runs);for(L t:gx)printf("%lld,",t);printf(" ");for(int i=0;i<m-1;i++){for(int j=0;j<m;j++)putchar('0'+GB.A[i][j]);putchar(' ');}puts("");}
