#include <bits/stdc++.h>
using namespace std; int n; 
// returns peaks, obj
pair<int,double> ev(const vector<double>&c,double*tb=0){ // c = step log-ratios
  vector<double> la(n+1,0);for(int i=0;i<n;i++)la[i+1]=la[i]+c[i];
  double lo=1e9,hi=-1e9;for(double x:c){lo=min(lo,-x);hi=max(hi,-x);} lo-=6;hi+=6; int M=max(400,(int)((hi-lo)*25));
  double p1=0,p2=0,best=1e9;int pk=0;double h=(hi-lo)/M;
  for(int s=0;s<=M;s++){double t=lo+h*s,mx=-1e300;static double L[64];for(int i=0;i<=n;i++){L[i]=la[i]+i*t;mx=max(mx,L[i]);}
    double Z=0,m=0;for(int i=0;i<=n;i++){L[i]=exp(L[i]-mx);Z+=L[i];m+=i*L[i];}m/=Z;double v=0,k=0;for(int i=0;i<=n;i++){double d=i-m;v+=d*d*L[i];k+=d*d*d*L[i];}
    double g=k/v; if(s>0&&p1>0&&g<=0)pk++;
    if(s>1){ if(p1>0&&p1<p2&&p1<g)best=min(best,p1); if(p1<0&&p1>p2&&p1>g)best=min(best,-p1);}
    p2=p1;p1=g;}
  return {pk,best};}
int main(int a,char**b){n=atoi(b[1]);mt19937_64 r(atoi(b[2]));double T=atof(b[3]);normal_distribution<double>N;uniform_real_distribution<double>U;
 auto t0=chrono::steady_clock::now();auto el=[&]{return chrono::duration<double>(chrono::steady_clock::now()-t0).count();};
 map<int,double> glob;int runs=0;
 while(el()<T){vector<double>c(n);double sc=exp(U(r)*2.5-.5),tr=U(r)*5;for(int i=0;i<n;i++)c[i]=N(r)*sc-tr*i;auto e=ev(c);double st=1;int fail=0;runs++;
  auto sco=[](pair<int,double>e){return e.first*10-min(e.second,9.);};
  while(fail<400&&el()<T){auto d=c;double w=st*exp(-4*U(r));if(U(r)<.5)d[r()%n]+=N(r)*w;else for(auto&x:d)x+=N(r)*w;auto f=ev(d);if(sco(f)>sco(e)){c=d;e=f;fail=0;}else fail++;}
  if(!glob.count(e.first)||e.second<glob[e.first]){glob[e.first]=e.second;}
  if(e.first>n){printf("FOUND n=%d peaks=%d:",n,e.first);for(double x:c)printf(" %.6f",x);puts("");break;}}
 printf("n=%d runs=%d",n,runs);for(auto&g:glob)printf(" [%d pics: %.4g]",g.first,g.second);puts("");}
