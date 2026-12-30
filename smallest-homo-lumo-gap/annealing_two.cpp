// chaines periodiques a liaisons dans les DEUX sens : bloc s, etiquettes -1,0,1 (0=rien,1:z^0,2:z^1 (bloc i vers colonne bloc i-1),3:z^-1). K blocs. Score = norme / norme de G de meme taille
#include <bits/stdc++.h>
using namespace std; int s,K,n; mt19937_64 R; static double a[80][160];
double score(const vector<int>&B){ for(int i=0;i<n;i++)for(int j=0;j<2*n;j++)a[i][j]=(j==i+n);
 for(int k=0;k<K;k++)for(int i=0;i<s;i++)for(int j=0;j<s;j++){int b=B[i*s+j];if(b==1)a[k*s+i][k*s+j]=1;if(b==2&&k)a[k*s+i][(k-1)*s+j]=1;if(b==3&&k<K-1)a[k*s+i][(k+1)*s+j]=1;}
 for(int k=0;k<n;k++){int p=k;for(int i=k+1;i<n;i++)if(fabs(a[i][k])>fabs(a[p][k]))p=i;if(fabs(a[p][k])<1e-7)return -99;if(p!=k)for(int j=0;j<2*n;j++)swap(a[p][j],a[k][j]);double v=1/a[k][k];for(int j=k;j<2*n;j++)a[k][j]*=v;for(int i=0;i<n;i++)if(i!=k&&a[i][k]!=0){double f=a[i][k];for(int j=k;j<2*n;j++)a[i][j]-=f*a[k][j];}}
 double q=0;for(int i=0;i<n;i++)for(int j=n;j<2*n;j++)q+=a[i][j]*a[i][j];return .5*log(q);}
int main(int c,char**v){s=atoi(v[1]);K=atoi(v[2]);n=s*K;R.seed(atoi(v[3]));double T=atof(v[4]);
 vector<double>x(n+5);double q=0;{vector<double>A(n+3);A[1]=A[2]=A[3]=1;for(int i=4;i<=n;i++)A[i]=A[i-1]+A[i-3];for(int i=1;i<=n;i++)q+=A[i]*A[i]*(n-i+1);}double base=.5*log(q);
 double gb=-99;vector<int>GB;auto t0=chrono::steady_clock::now();auto el=[&]{return chrono::duration<double>(chrono::steady_clock::now()-t0).count();};
 while(el()<T){vector<int>B(s*s,0);for(int i=0;i<s;i++)B[i*s+i]=1;double cur=score(B);int N=12000;
  for(int it=0;it<N&&el()<T;it++){double te=(1.2*pow(0.01,it/(double)N));auto C=B;int k=1+R()%3;for(int z=0;z<k;z++){int i=R()%s,j=R()%s;C[i*s+j]=R()%4;}bool ok=true;for(int i=0;i<s&&ok;i++){int r=0,d=0;for(int j=0;j<s;j++){r+=C[i*s+j]>0;d+=C[j*s+i]>0;}ok=r<=3&&d<=3;}if(!ok)continue;
   double y=score(C);if(y<-50)continue;if(y>=cur||exp((y-cur)/te)*4294967296.0>(R()&0xffffffff)){B=C;cur=y;if(y>gb+1e-7){gb=y;GB=C;}}}}
 int K0=K;printf("s=%d n=%d rapport/G=%.4f | ",s,n,exp(gb-base));for(int i=0;i<s;i++){for(int j=0;j<s;j++)putchar('0'+GB[i*s+j]);putchar(' ');}puts("");}
