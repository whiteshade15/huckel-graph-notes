// max de M(det B(z)/contenu)^(1/s), etiquettes -1,0,1 (3,1,2), degres<=3
#include <bits/stdc++.h>
using namespace std; typedef complex<double> C; int s; mt19937_64 R; const int N=64; C w[N];
double score(const vector<int>&B,vector<long>*co=nullptr,double*m0=nullptr){ static C a[20][20],D[N];
 for(int t=0;t<=N/2;t++){for(int i=0;i<s;i++)for(int j=0;j<s;j++){int b=B[i*s+j];a[i][j]=b==0?C(0):b==1?C(1):b==2?w[t]:conj(w[t]);}C d=1;
  for(int k=0;k<s;k++){int p=k;double bst=norm(a[k][k]);for(int i=k+1;i<s;i++){double q=norm(a[i][k]);if(q>bst+1e-12)bst=q,p=i;}if(bst<1e-18){d=0;break;}if(p!=k){for(int j=k;j<s;j++)swap(a[p][j],a[k][j]);d=-d;}d*=a[k][k];C iv=1./a[k][k];for(int i=k+1;i<s;i++)if(norm(a[i][k])>1e-24){C f=a[i][k]*iv;for(int j=k+1;j<s;j++)a[i][j]-=f*a[k][j];}}
  D[t]=d;if(t&&t<N/2)D[N-t]=conj(d);}
 long g=0;if(co)co->clear();bool nz=false;for(int e=-s;e<=s;e++){C x=0;for(int t=0;t<N;t++)x+=D[t]*w[((-e*t)%N+N)%N];long v=lround(x.real()/N);g=__gcd(g,labs(v));if(v)nz=true;if(co)co->push_back(v);}
 if(!nz)return -99; double L=0;for(int t=0;t<N;t++)L+=log(max(abs(D[t]),0.02));return (L/N-log((double)g))/s;}
int main(int c,char**v){s=atoi(v[1]);R.seed(atoi(v[2]));double T=atof(v[3]);for(int t=0;t<N;t++)w[t]=polar(1.,2*M_PI*t/N);
 double gb=-9;vector<int>GB;auto t0=chrono::steady_clock::now();auto el=[&]{return chrono::duration<double>(chrono::steady_clock::now()-t0).count();};
 while(el()<T){vector<int>B(s*s,0);for(int i=0;i<s;i++)B[i*s+i]=1;double cur=score(B);int IT=15000;
  for(int it=0;it<IT&&el()<T;it++){double te=.35/s*pow(.02,it/(double)IT);auto n=B;int k=1+R()%4;for(int z=0;z<k;z++){int i=R()%s,j=R()%s;n[i*s+j]=n[i*s+j]?(R()%2?0:1+R()%3):1+R()%3;
     }bool ok=true;for(int i=0;i<s&&ok;i++){int r=0,d=0;for(int j=0;j<s;j++){r+=n[i*s+j]>0;d+=n[j*s+i]>0;}ok=r<=3&&d<=3;}if(!ok)continue;
   double y=score(n);if(y<-50)continue;if(y>=cur||exp((y-cur)/te)*4294967296.0>(R()&0xffffffff)){B=n;cur=y;if(y>gb+1e-9){gb=y;GB=n;}}}}
 vector<long>co;score(GB,&co);printf("s=%d taux=%.6f poly=",s,exp(gb));for(long x:co)printf("%ld,",x);printf(" ");for(int i=0;i<s;i++){for(int j=0;j<s;j++)putchar('0'+GB[i*s+j]);putchar(' ');}puts("");}
