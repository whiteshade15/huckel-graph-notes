#include <bits/stdc++.h>
using namespace std; typedef double D; typedef vector<D> V;
mt19937_64 rg; D U(){return uniform_real_distribution<D>(0,1)(rg);} D G(){return normal_distribution<D>()(rg);}
struct Sp{V l,la; D c;}; // species
struct Cf{vector<Sp> s; D A,B;}; // A,B logs
char mode; bool integ;
// moments relative to dominant state
static inline void mom(const Sp&S,D t,D&k2,D&k3,D&k4,D&a3,D&s4){int n=S.l.size();int im=0;D mx=-1e300;D e[40];
 for(int i=0;i<n;i++){e[i]=S.l[i]*t+S.la[i];if(e[i]>mx){mx=e[i];im=i;}}
 D Z=0,M1=0,M2=0,M3=0,M4=0,m3=0;for(int i=0;i<n;i++){D p=exp(e[i]-mx);Z+=p;D d=S.l[i]-S.l[im];D x=p*d;M1+=x;x*=d;M2+=x;x*=d;M3+=x;m3+=fabs(x);x*=d;M4+=x;}
 M1/=Z;M2/=Z;M3/=Z;M4/=Z;m3/=Z;k2=M2-M1*M1;k3=M3-3*M1*M2+2*M1*M1*M1;k4=M4-4*M1*M3-3*M2*M2+12*M1*M1*M2-6*M1*M1*M1*M1;
 a3=m3+3*fabs(M1)*M2+2*fabs(M1*M1*M1);s4=M4+4*fabs(M1*M3)+3*M2*M2+12*M1*M1*M2+6*M1*M1*M1*M1;}
D F(const Cf&C,D t){D a,b,c,d,e; if(mode=='A'||mode=='4'||mode=='3'||mode=='K'){mom(C.s[0],t,a,b,c,d,e);if(!(a>1e-280))return NAN;D r=b/a,q=c/a,m=q+3*a;
 if(mode=='A')return r/sqrt(m); if(mode=='4')return (2*q-3*r*r)/(2*m+3*r*r); if(mode=='K')return q/m; return (2+t*r)/(2+fabs(t*r));}
 D s=0,n=0;for(auto&S:C.s){mom(S,t,a,b,c,d,e);s+=S.c*b;n+=S.c*a;} if(C.A>-1e200){D x=exp(C.A+t),y=exp(C.B-t);s+=x-y;n+=x+y;} return n>1e-280?s/n:NAN;}
void grid(const Cf&C,V&g){g.clear();static const D z[]={-14,-9,-6,-4.5,-3.5,-2.7,-2,-1.4,-.9,-.4,0,.4,.9,1.4,2,2.7,3.5,4.5,6,9,14};
 for(auto&S:C.s){int n=S.l.size();for(int i=0;i<n;i++)for(int j=0;j<i;j++){D d=S.l[i]-S.l[j],t=(S.la[j]-S.la[i])/d;for(D q:z)g.push_back(t+q/d);}}
 D lo=*min_element(g.begin(),g.end()),hi=*max_element(g.begin(),g.end());
 if(C.A>-1e200){for(D q=-30;q<=30;q+=1){g.push_back(-C.A+q);g.push_back(C.B+q);} lo=min(lo,-C.A-30);hi=max(hi,-C.A+30);lo=min(lo,C.B-60);
   D m=min(hi,-C.A+40.),k=max(lo,C.B-40.);vector<D> h;for(D x:g)if(x>=k&&x<=m)h.push_back(x);g=h;}
 if(mode=='3'){V h;for(D x:g)if(x>0)h.push_back(x);D b=hi>0?hi:1;for(D q=0;q<14;q+=.2)h.push_back(b*exp(-q));g=h;}
 else for(int i=0;i<=60;i++)g.push_back(lo+(hi-lo)*i/60);
 sort(g.begin(),g.end());D mxd=0;for(auto&S:C.s)mxd=max(mxd,S.l.back());if(C.A>-1e200)mxd=max(mxd,1.);V h;for(D x:g)if(h.empty()||x-h.back()>(mode=='3'?1e-3*min(1./mxd,x):0.02/mxd))h.push_back(x);g=h;}
const D TOL=1e-8;
int eval(const Cf&C,D&cl){static thread_local V g;grid(C,g);int ch=0,ls=0;D p2=0,p1=0;cl=1;int k=0;for(D t:g){D f=F(C,t);if(!(fabs(f)<=1e3))continue;if(fabs(f)<TOL)continue;int s=f>0?1:-1;if(ls&&s!=ls)ch++;ls=s;
  if(k>=2){ if(p1>0&&p2>p1&&f>p1)cl=min(cl,p1);if(p1<0&&p2<p1&&f<p1)cl=min(cl,-p1);} p2=p1;p1=f;k++;}return ch;}
V lam(int n){V l(n+1);if(integ){for(int i=0;i<=n;i++)l[i]=i;return l;}int ty=rg()%5;V g(n);D sc=8*U();
 for(int i=0;i<n;i++){if(ty==0)g[i]=1;else if(ty==1)g[i]=exp(-sc*U());else if(ty==2)g[i]=exp(-sc*i/n*1.5);else if(ty==3)g[i]=exp(-sc*min(i,n-1-i)/ (D)n*2);else g[i]=exp(-sc*(n/2-fabs(i-(n-1)/2.))/n*2+.5*G());}
 if(ty==2&&U()<.5)reverse(g.begin(),g.end());D s=0;for(D x:g)s+=x;l[0]=0;for(int i=0;i<n;i++)l[i+1]=l[i]+g[i]*n/s;return l;}
V las(const V&l){int n=l.size()-1;V a(n+1);int ty=rg()%5;D sc=exp(-2+7*U());if(ty==0)for(auto&x:a)x=sc*G();
 else if(ty==1){for(int i=0;i<=n;i++)a[i]=-sc*l[i]*l[i]*.1+.3*G()*sc*.1;}
 else if(ty==2){a[0]=0;for(int i=1;i<=n;i++)a[i]=a[i-1]-(l[i]-l[i-1])*sc*G();}
 else if(ty==3){for(int i=0;i<=n;i++)a[i]=(i==0||i==n)?0:-sc*U();}
 else { // product of quadratics near positive axis, integer case, lambda index
  for(int tr=0;tr<200;tr++){V p{1};while((int)p.size()<=n){ if((int)p.size()==n||U()<.4){D r=exp(2*G());V q(p.size()+1);for(size_t i=0;i<p.size();i++){q[i]+=p[i]*r;q[i+1]+=p[i];}p=q;}else{D r=exp(2*G()),c=cos(M_PI*(U()<.7?.3+.5*U():U()));V q(p.size()+2);for(size_t i=0;i<p.size();i++){q[i]+=p[i]*r*r;q[i+1]-=2*c*r*p[i];q[i+2]+=p[i];}p=q;}}
   bool ok=(int)p.size()==n+1;for(D x:p)ok&=x>1e-14;if(ok){for(int i=0;i<=n;i++)a[i]=log(p[i]);return a;}}
  for(auto&x:a)x=sc*G();}
 return a;}
int main(int c,char**v){mode=v[1][0];integ=atoi(v[2]);D secs=atof(v[3]);rg.seed(atoi(v[4]));vector<int> ns;for(int i=5;i<c;i++)ns.push_back(atoi(v[i]));int N=0;for(int x:ns)N+=x;
 int bound= mode=='4'?2*N-2: mode=='K'?2*N:(mode=='1'||mode=='B')?2*N+1:2*N-1;
 // mode 1: one species + water; 2: several; B: several with n_j=1 + water; W: several + water
 if(mode=='W')bound=2*N+1;bool water=mode=='1'||mode=='B'||mode=='W';
 auto t0=chrono::steady_clock::now();long ev=0,rs=0,viol=0;map<int,long>H;D bestcl=1;
 auto el=[&]{return chrono::duration<D>(chrono::steady_clock::now()-t0).count();};
 while(el()<secs){Cf C;C.A=C.B=-1e300;D sp=exp(4*U()-1);for(int n:ns){Sp S;S.l=lam(n);S.la=las(S.l);D sh=sp*G();for(int i=0;i<=n;i++)S.la[i]-=S.l[i]*sh;S.c=exp(3*G());C.s.push_back(S);}
  if(water){D w=exp(5*U()-1);C.A=-w*(1+G()*.5)-2*U();C.B=-w*(1+.5*G())-2*U();}
  D cl;int k=eval(C,cl);rs++;D T=exp(-6*U());int stag=0;for(int it=0;it<3000&&stag<700;it++){Cf X=C;int m=1+rg()%2;D st=T*exp(-7*U()*U())*10;while(m--){Sp&S=X.s[rg()%X.s.size()];D u=U();int n=S.l.size()-1;
     if(u<.6)S.la[rg()%(n+1)]+=st*G();else if(u<.75&&!integ){V g(n);int i=rg()%n;for(int j=0;j<n;j++)g[j]=S.l[j+1]-S.l[j];g[i]*=exp(min(st,1.)*G());D s=0;for(D x:g)s+=x;for(D&x:g)x=max(x*n/s,1e-5*n);for(int j=0;j<n;j++)S.l[j+1]=S.l[j]+g[j];}
     else if(u<.87&&ns.size()>1)S.c*=exp(min(st,2.)*G());else if(u<.93){D d=st*G();for(int i=0;i<=n;i++)S.la[i]-=S.l[i]*d;}
     else if(water){if(U()<.5)X.A+=st*G();else X.B+=st*G();}}
    D c2;int k2=eval(X,c2);ev++;if(k2>k||(k2==k&&c2<=cl)){if(k2>k||c2<cl)stag=0;C=X;k=k2;cl=c2;if(k>bound){viol++;if(viol<=6){printf("VIOL count=%d bound=%d water %.17g %.17g\n",k,bound,C.A,C.B);for(auto&S:C.s){printf(" c=%.17g l=",S.c);for(D x:S.l)printf("%.17g,",x);printf(" la=");for(D x:S.la)printf("%.17g,",x);puts("");}}break;}}else stag++;}
  H[k]++;if(k==bound)bestcl=min(bestcl,cl);}
 printf("mode %c int%d n=",mode,integ);for(int x:ns)printf("%d ",x);printf("bound %d evals %ld restarts %ld viol %ld bestcl@max %.2g hist:",bound,ev,rs,viol,bestcl);for(auto&h:H)printf(" %d:%ld",h.first,h.second);puts("");}
