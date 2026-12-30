#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <random>
#include <ctime>
using namespace std; int main(int c,char**v){int M;scanf("%d",&M);vector<int>N(4*M);for(auto&x:N)scanf("%d",&x);int n=M/46,P=atoi(v[1])*n; double T=atof(v[2]);mt19937_64 r(atoi(v[3]));
 vector<int>s(M),a,b;int best=1e9;clock_t t0=clock();uniform_real_distribution<double>U(0,1);
 while((clock()-t0)/1e6<T){a.clear();b.clear();vector<int>p(M);for(int i=0;i<M;i++)p[i]=i;for(int i=M-1;i>0;i--)swap(p[i],p[r()%(i+1)]);fill(s.begin(),s.end(),0);for(int i=0;i<M;i++)if(i<P){s[p[i]]=1;a.push_back(p[i]);}else b.push_back(p[i]);
  auto d=[&](int x){int k=0;for(int j=0;j<4;j++)k+=s[N[4*x+j]];return k;};int E=0;for(int x:a)E+=d(x);E/=2;long S=4000000;
  for(long k=0;k<S;k++){double b1=1.0+7.0*k/S;int i=r()%a.size(),j=r()%b.size(),x=a[i],y=b[j];int e=-d(x);s[x]=0;e+=d(y);if(e<=0||U(r)<exp(-b1*e)){s[y]=1;a[i]=y;b[j]=x;E+=e;if(E<best){best=E;printf("%d mailles: Pn-Pn=%d soit %.3f\n",n,E,(double)E/n);fflush(stdout);}}else s[x]=1;}}}
