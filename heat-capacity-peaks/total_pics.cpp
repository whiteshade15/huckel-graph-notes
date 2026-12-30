// pics de C = t^2 var(E) sur t<0 et t>0 ; montee locale sur le total ; args n graine sec entier(0/1)
#include <bits/stdc++.h>
using namespace std; int n; vector<double> T;
struct S{vector<double> e,l;};
pair<int,int> cnt(const S&s){int side[2]={0,0};double pv=-1e300;int up=1;
 for(int k=0;k<2;k++){double prev=-1;bool inc=true;int c=0;
  for(double u:T){double t=k?u:-u;double m=-1e300;vector<double>a(n+1);for(int i=0;i<=n;i++){a[i]=s.l[i]+s.e[i]*t;m=max(m,a[i]);}
   double Z=0;for(auto&x:a){x=exp(x-m);Z+=x;}double v=0;for(int i=0;i<=n;i++)for(int j=0;j<i;j++)v+=a[i]*a[j]*(s.e[i]-s.e[j])*(s.e[i]-s.e[j]);
   double y=t*t*v/Z/Z; if(y<1e-12)y=0; if(y>prev*(1+1e-9)){inc=true;prev=y;}else if(y<prev*(1-1e-9)){if(inc)c++;inc=false;prev=y;}}
  side[k]=c;}
 return {side[0],side[1]};}
int main(int c,char**v){n=atoi(v[1]);mt19937_64 g(atoi(v[2]));double sec=atof(v[3]);int in=atoi(v[4]);for(double x=-7;x<7;x+=.02)T.push_back(exp(x));
 normal_distribution<double>N;uniform_real_distribution<double>U;int best=0,b1=0;long ev=0;auto t0=chrono::steady_clock::now();
 while(chrono::duration<double>(chrono::steady_clock::now()-t0).count()<sec){S s;s.e.resize(n+1);s.l.resize(n+1);double w=exp(3*U(g)+1);
  double q=0;for(int i=0;i<=n;i++){s.e[i]=in?i:q;q+=exp(2*N(g));s.l[i]=w*N(g);}
  auto p=cnt(s);int cur=p.first+p.second;
  for(int k=0;k<150;k++){S r=s;int i=g()%(n+1);if(in||g()%2)r.l[i]+=w*.4*N(g);else{r.e[i]+=.3*N(g)*(fabs(r.e[i])+1);sort(r.e.begin(),r.e.end());}
   auto q=cnt(r);ev++;int z=q.first+q.second;if(z>=cur){s=r;cur=z;} b1=max(b1,max(q.first,q.second));
   if(z>best){best=z;printf("n=%d total %d (%d,%d)\n",n,z,q.first,q.second);}}}
 printf("FIN n=%d entier=%d total max %d, un cote max %d, evals %ld\n",n,in,best,b1,ev);}
