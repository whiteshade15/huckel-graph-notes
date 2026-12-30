// modes: W water: Var+A e^t+B e^-t ; M mixture of two polys n1,n2 ; C heat capacity t^2 Var, real energies
#include <bits/stdc++.h>
using namespace std; char mode;int n1,n2;typedef vector<double> V;
static void cum(const double*la,const double*E,int n,double t,double&m,double&v,double&k){double L[40],mx=-1e300,Z=0;for(int i=0;i<=n;i++){L[i]=la[i]+E[i]*t;mx=max(mx,L[i]);}m=v=k=0;for(int i=0;i<=n;i++){L[i]=exp(L[i]-mx);Z+=L[i];m+=E[i]*L[i];}m/=Z;for(int i=0;i<=n;i++){double d=E[i]-m;v+=d*d*L[i];k+=d*d*d*L[i];}v/=Z;k/=Z;}
int npar(){return mode=='W'?n1+2:mode=='M'?n1+n2+1:2*n1;}
int bound(){return mode=='M'?n1+n2:n1;}
pair<int,double> ev(const V&c){double la[40],lb[40],E[40],F[40];la[0]=lb[0]=E[0]=F[0]=0;double lo=1e9,hi=-1e9;
 for(int i=0;i<n1;i++){la[i+1]=la[i]+c[i];E[i+1]=i+1;lo=min(lo,-c[i]);hi=max(hi,-c[i]);}
 if(mode=='M')for(int i=0;i<n2;i++){double x=c[n1+i];lb[i+1]=lb[i]+x;F[i+1]=i+1;lo=min(lo,-x);hi=max(hi,-x);}
 if(mode=='C'){for(int i=0;i<n1;i++)E[i+1]=E[i]+exp(c[n1+i]); lo=-14;hi=8; double mn=0;}
 lo-=6;hi+=6;int M=max(400,(int)((hi-lo)*25));double A=0,B=0;if(mode=='W'){A=exp(c[n1]);B=exp(c[n1+1]);}double q=mode=='M'?exp(c[n1+n2]):0;
 double p1=0,p2=0,best=1e9;int pk=0;double h=(hi-lo)/M;
 for(int s=0;s<=M;s++){double t=lo+h*s,m,v,k,g;
  if(mode=='C'){double b=exp(t);cum(la,E,n1,-b,m,v,k);if(v<1e-250){g=-1;if(p1<0)break;} else g=2-b*k/v;}
  else{cum(la,E,n1,t,m,v,k);if(mode=='W'){v+=A*exp(t)+B*exp(-t);k+=A*exp(t)-B*exp(-t);}else{double m2,v2,k2;cum(lb,F,n2,t,m2,v2,k2);v+=q*v2;k+=q*k2;}g=k/v;}
  if(s&&p1>0&&g<=0)pk++; if(s>1){if(p1>0&&p1<p2&&p1<g)best=min(best,p1);if(p1<0&&p1>p2&&p1>g)best=min(best,-p1);}p2=p1;p1=g;}
 return{pk,best};}
int main(int a,char**b){mode=b[1][0];n1=atoi(b[2]);n2=atoi(b[3]);double T=atof(b[4]);mt19937_64 r(7);normal_distribution<double>N;uniform_real_distribution<double>U;auto t0=chrono::steady_clock::now();auto el=[&]{return chrono::duration<double>(chrono::steady_clock::now()-t0).count();};
 map<int,pair<double,int>>G;int runs=0;int np=npar();auto sco=[](pair<int,double>e){return e.first*10-min(e.second,9.);};
 while(el()<T){V c(np);double sc=exp(U(r)*2.5-.5),tr=U(r)*5;for(int i=0;i<np;i++)c[i]=N(r)*sc;for(int i=0;i<n1;i++)c[i]-=tr*i;if(mode=='W'){c[n1]-=5;c[n1+1]-=5;}
  auto e=ev(c);int f=0;runs++;while(f<400&&el()<T){auto d=c;double w=2*exp(-5*U(r));if(U(r)<.5)d[r()%np]+=N(r)*w;else for(auto&x:d)x+=N(r)*w;auto z=ev(d);if(sco(z)>sco(e)){c=d;e=z;f=0;}else f++;}
  auto&g=G[e.first];if(!g.second++)g.first=e.second;g.first=min(g.first,e.second);
  if(e.first>bound()){printf("FOUND %c %d %d pics=%d:",mode,n1,n2,e.first);for(double x:c)printf(" %.8f",x);puts("");break;}}
 printf("%c %d %d runs=%d",mode,n1,n2,runs);for(auto&g:G)printf(" [%d: x%d sh %.3g]",g.first,g.second.second,g.second.first);puts("");}
