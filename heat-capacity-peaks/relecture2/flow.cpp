#include "lib.h"
// le long de sigma dans [0,1/E_n): passages de y par l ; comparaison finale avec y_Q
int main(int c,char**v){double secs=atof(v[1]);rg.seed(atoi(v[2]));auto t0=chrono::steady_clock::now();auto el=[&]{return chrono::duration<double>(chrono::steady_clock::now()-t0).count();};
 long runs=0,steps=0,drop=0,amb=0,rise=0,okfin=0,badfin=0,skip=0;map<int,long>dec;map<pair<int,int>,long> fin;V ex,exq;
 while(el()<secs){int n=1+rg()%5;Sys S;do S=rnd(n);while(0);bool ok=1;for(int i=0;i<n;i++)if(!(S.E[i+1]-S.E[i]>1e-6L))ok=0;if(!ok)continue;D mL=0;for(D x:S.L)mL=max(mL,fabsl(x));if(mL>2000)continue;
  extrema(S,ex,.02L);if(ex.empty())continue;D mx=*max_element(ex.begin(),ex.end());D l;if(U()<.5&&ex.size()>1){int i=rg()%(ex.size()-1);l=ex[i]+(ex[i+1]-ex[i])*(.02L+.96L*U());}else l=mx*expl(-5*U());if(U()<.1)l*=2;if(l<1e-4L)continue;D k=1+l;
  runs++;int last=cross(ex,l);
  // systeme limite Q
  Sys Q;for(int i=0;i<n;i++){D f=1-S.E[i]/S.E[n];Q.E.push_back(S.E[i]/f);Q.L.push_back(S.L[i]-k*logl(f));}
  if(n>1)extrema(Q,exq,.02L);else exq.clear();int cq=cross(exq,l);D gq=1;for(D x:exq)gq=min(gq,fabsl(x/l-1));
  int cf=-1;bool conv=0;
  for(D e=0;e<=40;e+=(e<3?.15L:1)){ // 1-sigma E_n = exp(-e*2.3*..)
   D h=expl(-e*2.302585L*(e<3?1:1));Sys X=S;D om=1-h;for(int i=0;i<=n;i++){D f=i==n?h:1-om*S.E[i]/S.E[n];X.E[i]=S.E[i]/f;X.L[i]=S.L[i]-k*logl(f);}
   if(X.E[n]/ (X.E[1]>0?X.E[1]:1)>1e45L)break;
   extrema(X,ex,.02L);int cc=cross(ex,l);D g=1;for(D x:ex)g=min(g,fabsl(x/l-1));steps++;if(cc<last){if(g<1e-6L)amb++;else{drop++;if(drop<5){printf("BAISSE %d->%d e=%.2Lf l=%.18Lg",last,cc,e,l);pr(S);}}}else if(cc>last){rise++;dec[cc-last]++;}last=max(last,cc);cf=cc;}
  if(gq<1e-3L){skip++;continue;} fin[{n,cf-cq}]++; if(cf==cq+2)okfin++;else{badfin++;if(badfin<5){printf("FINAL n=%d %d vs Q %d l=%.18Lg",n,cf,cq,l);pr(S);}}
 }
 printf("departs %ld pas %ld baisses %ld (ambigues %ld) montees %ld ; final=Q+2: %ld, autre %ld, l quasi critique %ld ;",runs,steps,drop,amb,rise,okfin,badfin,skip);for(auto&f:fin)printf(" (n=%d,ecart %d):%ld",f.first.first,f.first.second,f.second);for(auto&d:dec)printf(" saut+%d:%ld",d.first,d.second);puts("");}
