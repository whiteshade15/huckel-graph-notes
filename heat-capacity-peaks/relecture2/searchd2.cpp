#include "libd.h"
// montee : (nb d'extrema, proximite d'un extremum supplementaire)
int score(const Sys&S,D&cl,D step){static V g;grid(S,g,step);int ch=0,ls=0,k=0;D p1=0,p2=0;cl=1e9;for(D t:g){Val v=ev(S,t);if(!(v.f==v.f)||v.y<1e-290)continue;D f=v.f;if(fabs(f)<1e-10)continue;int s=f>0?1:-1;if(ls&&s!=ls)ch++;ls=s;
  D h=f/(2+fabs(f-2));if(k>=2){if(p1>0&&p2>p1&&h>p1)cl=min(cl,p1);if(p1<0&&p2<p1&&h<p1)cl=min(cl,-p1);}p2=p1;p1=h;k++;}return ch;}
int main(int c,char**v){int n=atoi(v[1]);double secs=atof(v[2]);rg.seed(atoi(v[3])*1000+n);auto t0=chrono::steady_clock::now();auto el=[&]{return chrono::duration<double>(chrono::steady_clock::now()-t0).count();};
 long evs=0,rs=0,vi=0,viC=0;map<int,long>H;D best=1e9;V ex;while(el()<secs){Sys S=rnd(n);{D q=0;for(D x:S.L)q=max(q,fabs(x));if(q>1e5)continue;}D cl;int k=score(S,cl,.08);rs++;evs++;D T=exp(-5*U());int st=0;
  for(int it=0;it<1500&&st<350&&el()<secs;it++){Sys X=S;int m=1+rg()%2;D h=T*exp(-6*U()*U())*10;while(m--){if(U()<.6)X.L[1+rg()%n]+=h*Gs();else if(U()<.6){int i=1+rg()%n;D d=X.E[i]-X.E[i-1],q=d*exp(min(h,(D)2)*Gs())-d;for(int j=i;j<=n;j++)X.E[j]+=q;}else{D q=h*Gs();int i=1+rg()%n;for(int j=i;j<=n;j++)X.L[j]+=q;}}
   bool ok=1;for(int i=0;i<n;i++)if(!(X.E[i+1]-X.E[i]>1e-9*X.E[i+1]))ok=0;for(D x:X.L)if(fabs(x)>1e5)ok=0;if(!ok)continue;
   D c2;int k2=score(X,c2,.08);evs++;if(k2>k||(k2==k&&c2<=cl)){if(k2>k||c2<cl)st=0;S=X;k=k2;cl=c2;if(k>2*n-1){vi++;if(vi<4){printf("VIOL %d",k);pr(S);}break;}}else st++;}
  H[k]++;if(k==2*n-1)best=min(best,cl);NG=6000;extrema(S,ex,.02,1e-10);NG=500;int mc=0;for(D a:ex){mc=max(mc,cross(ex,a*(1-1e-9)));mc=max(mc,cross(ex,a*(1+1e-9)));}if(mc>2*n)viC++;}
 printf("n=%d evals %ld departs %ld extrema>2n-1: %ld ; passages>2n: %ld ; hist extrema:",n,evs,rs,vi,viC);for(auto&h:H)printf(" %d:%ld",h.first,h.second);printf(" proximite min %.2g\n",best);}
