// comptage des changements de signe de C'(t) sur R, C=t^2 k2. q=2+t k3/k2 ; signe C' = signe(t q)
// maxima = (chgts de q sur R + 2)/2.  modes : general / equidistant / quasi.  Recherche locale avec bonus.
#include <bits/stdc++.h>
using namespace std; typedef double D; int n; mt19937_64 g;
D U(){return uniform_real_distribution<D>(0,1)(g);} D N(){return normal_distribution<D>()(g);}
struct S{vector<D> e,l;};
struct Q{D c3,c4,c5;};
Q cum(const S&s,D t){ int m=s.e.size(); D mx=-1e300,m2=-1e300;int k=0; D w[16];
 for(int i=0;i<m;i++){w[i]=s.l[i]+s.e[i]*t; if(w[i]>mx){m2=mx;mx=w[i];k=i;}else m2=max(m2,w[i]);}
 D eta=exp(m2-mx),Sg=0,M=0; for(int i=0;i<m;i++)if(i!=k){w[i]=exp(w[i]-m2);Sg+=w[i];} D pk=1/(1+eta*Sg);
 for(int i=0;i<m;i++)if(i!=k){w[i]*=pk;M+=w[i]*(s.e[i]-s.e[k]);} D m1=eta*M;
 D a2=pk*eta*M*M,a3=-pk*eta*eta*M*M*M,a4=pk*eta*eta*eta*M*M*M*M,a5=-pk*eta*eta*eta*eta*M*M*M*M*M;
 for(int i=0;i<m;i++)if(i!=k){D d=s.e[i]-s.e[k]-m1,x=w[i]*d*d;a2+=x;a3+=x*d;a4+=x*d*d;a5+=x*d*d*d;}
 return {a3/a2,a4/a2-3*a2*eta,a5/a2-10*a3*eta};}
vector<D> grid; 
// renvoie (chgts, score)
int cnt(const S&s,D&bonus,int*side=0){ int c=0; bonus=0; D best=0; if(side)side[0]=side[1]=0;
 for(int sg=-1;sg<=1;sg+=2){ // t=sg*u, u croissant depuis 0 ; q(0)=2>0
  int cur=1; D ext=0; D p1=2,p2=2; 
  for(D u:grid){ D t=sg*u; Q z=cum(s,t); if(!(z.c3==z.c3))break; D q=2+t*z.c3; int si=q>0?1:-1; if(si!=cur){c++;cur=si;if(side)side[(sg+1)/2]++;}
   // extremum local rate : minimum positif (cur>0) ou maximum negatif
   if((p1<p2&&p1<q&&p1>0)||(p1>p2&&p1>q&&p1<0)) best=max(best,1/(1+fabs(p1)));
   p2=p1;p1=q;}
  if(cur>0){c++;if(side)side[(sg+1)/2]++;}
 }
 bonus=best; return c;}
// comptage certifie (majorations de Lipschitz, energies ramenees a une etendue 1)
long steps; bool okc;
int cert(const S&s0,int*side){ S s=s0; D R=0; {D a=1e300,b=-1e300;for(D x:s.e){a=min(a,x);b=max(b,x);} R=b-a;for(D&x:s.e)x=(x-a)/R;}
 int m=s.e.size(); vector<D> e=s.e; sort(e.begin(),e.end()); D gap=min(e[1]-e[0],e[m-1]-e[m-2]),l0=1e300,l1=-1e300;for(D x:s.l){l0=min(l0,x);l1=max(l1,x);}
 D gm=1;for(int i=1;i<m;i++)gm=min(gm,e[i]-e[i-1]); D Tm=(l1-l0+45)/gm; // au-dela : etat extreme seul, |k3/k2| ~ gap
 okc=true; steps=0; int c=0; side[0]=side[1]=0;
 for(int sg=-1;sg<=1;sg+=2){ D a=0; int cur=1; D h=1e-2; auto q=[&](D u,D&dq){Q z=cum(s,sg*u);D t=sg*u;dq=z.c3+t*(z.c4-z.c3*z.c3);return 2+t*z.c3;};
  while(a<Tm){ if(++steps>6000000){okc=false;return -1;} D mid=a+h/2,dq; D v=q(mid,dq); D B=a+h; D L1=1+2*B,L2=4+8.5*B; bool good=false;
   if(fabs(v)>L1*h/2*1.0000001+1e-9*(1+mid))good=true; else if(fabs(dq)>L2*h/2*1.0000001+1e-9*(1+mid))good=true;
   if(!good){h/=2; if(h<1e-10){okc=false;return -1;}continue;}
   D x; D ve=q(B,x); if(fabs(ve)<1e-11){h*=0.83;continue;} int si=ve>0?1:-1; if(si!=cur){c++;cur=si;side[(sg+1)/2]++;} a=B; h*=1.5; }
  if(cur!=-1)okc=false; }
 return c;}
int main(int ac,char**av){ n=atoi(av[1]); int mode=atoi(av[2]); g.seed(atoi(av[3])); D sec=atof(av[4]);
 for(D x=-2.5;x<8.5;x+=0.03)grid.push_back(exp(x));
 auto t0=chrono::steady_clock::now(); auto el=[&]{return chrono::duration<D>(chrono::steady_clock::now()-t0).count();};
 long ev=0,certs=0,cf=0,cbad=0,over=0; map<pair<int,int>,long> H; int mxc=0,mcert=0; 
 while(el()<sec){ S s; s.e.resize(n+1);s.l.resize(n+1); D sp=exp(U()*3.5);
  for(int i=0;i<=n;i++)s.e[i]=i; if(mode==1){D a=0;for(int i=0;i<=n;i++){s.e[i]=a;a+=exp(1.2*N());}}
  D x0=N()*sp; for(int i=0;i<=n;i++)s.l[i]=N()*sp; 
  D b; int c=cnt(s,b); ev++; D f=c+b; D step=1; int stall=0;
  for(int it=0;it<500&&stall<140;it++){ S z=s; D st=step*exp(2*N()-1.5); for(int i=0;i<=n;i++){ if(U()<.5)z.l[i]+=st*N()*2; if(mode==1&&U()<.4)z.e[i]+=0.3*st*N()*0.5; }
   if(mode==1){bool bad=false;for(int i=1;i<=n;i++)if(z.e[i]-z.e[i-1]<0.02)bad=true;if(bad)continue;}
   D b2;int c2=cnt(z,b2);ev++; D f2=c2+b2; if(f2>=f){if(f2>f+1e-6)stall=0;else stall++;f=f2;s=z;c=c2;}else stall++; }
  mxc=max(mxc,c); int sd[2]; D bb; cnt(s,bb,sd); H[{(sd[0]+1)/2,(sd[1]+1)/2}]++; if(c>2*n){over++; printf("DEPASSEMENT %d :",c);for(D x:s.e)printf(" %.17g",x);printf(" |");for(D x:s.l)printf(" %.17g",x);puts("");}
  if(certs<400||c>2*n){int s2[2];int cc=cert(s,s2);certs++; if(!okc)cf++; else {mcert=max(mcert,cc); if(cc!=c)cbad++;}}
 }
 printf("n=%d mode=%d graine %s evals %ld max chgts %d => total pics %d (borne n+1=%d) | certifies %ld (non conclus %ld, differents %ld) max certifie total %d | depass %ld | repart (T<0,T>0):",n,mode,av[3],ev,mxc,(mxc+2)/2,n+1,certs,cf,cbad,(mcert+2)/2,over);
 for(auto&h:H)printf(" (%d,%d):%ld",h.first.first,h.first.second,h.second); puts("");
}
