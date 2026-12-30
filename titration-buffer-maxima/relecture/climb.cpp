// recherche: ./climb N mode seed seconds ; mode 1,2,3: S^(k) signaux reels; 4: beta'+eau; 5: beta' sans eau; 6: S''+eau signes quelconques
#include <bits/stdc++.h>
using namespace std; typedef double d; mt19937_64 g; 
d U(){return uniform_real_distribution<d>(0,1)(g);} d G(){return normal_distribution<d>(0,1)(g);}
vector<vector<int>> parts; void gen(int r,int m,vector<int>&c){if(!r){parts.push_back(c);return;}for(int i=min(r,m);i>0;i--){c.push_back(i);gen(r-i,i,c);c.pop_back();}}
int N,mode; const int GR=360; const d T=22; d X[GR][8];
struct Sys{vector<vector<d>> la,f; d A,B; int sA,sB;};
d w[GR],nz[GR],na[GR];
int bound(){return mode==1?N-1:mode==2||mode==5?2*N-1:mode==3?3*N-1:2*N+1;}
int cnt; 
d score(const Sys&s){
 for(int q=0;q<GR;q++){w[q]=0;nz[q]=0;na[q]=0;}
 for(size_t j=0;j<s.la.size();j++){int n=s.la[j].size();d a[8];for(int i=0;i<n;i++)a[i]=exp(s.la[j][i]);const d*f=s.f[j].data();
  for(int q=0;q<GR;q++){d p[8],Z=0,m=0,F=0;for(int i=0;i<n;i++){p[i]=a[i]*X[q][i];Z+=p[i];m+=i*p[i];F+=f[i]*p[i];}m/=Z;F/=Z;
   d r=0,c=0,v=0,ab=0;for(int i=0;i<n;i++){d D=i-m,h=(f[i]-F)*p[i]/Z,D2=D*D; if(mode==1){r+=h*D;ab+=fabs(h*D);}else if(mode==3){r+=h*D*D2;ab+=fabs(h*D*D2);c+=h*D;v+=p[i]/Z*D2;}else{r+=h*D2;ab+=fabs(h*D2);}}
   if(mode==3){r-=3*c*v;ab+=fabs(3*c*v);} w[q]+=r;nz[q]+=ab;{d z=0;for(int i=0;i<n;i++)z+=(fabs(f[i])+fabs(F))*p[i]/Z*(mode==1?fabs(i-m):mode==3?fabs((i-m)*(i-m)*(i-m))+3*fabs(i-m):(i-m)*(i-m));na[q]+=z;}}}
 if(mode==4||mode==6)for(int q=0;q<GR;q++){d x=X[q][1],a=s.sA*exp(s.A)*x,b=-s.sB*exp(s.B)/x;w[q]+=a+b;nz[q]+=fabs(a)+fabs(b);}
 // normalise, signes
 cnt=0;int last=0; d best=0; vector<d> e; // extrema de |w|/nz par plage
 static d y[GR];int m=0;for(int q=0;q<GR;q++){if(nz[q]>0&&fabs(w[q])>1e-11*nz[q]&&fabs(w[q])>1e-12*na[q])y[m++]=w[q]/nz[q];}
 for(int i=0;i<m;i++){int sg=y[i]>0?1:-1;if(last&&sg!=last)cnt++;last=sg;}
 for(int i=1;i+1<m;i++){d u=fabs(y[i]);if((y[i]>0)==(y[i-1]>0)&&(y[i]>0)==(y[i+1]>0)&&u<=fabs(y[i-1])&&u<fabs(y[i+1])){
   d L=u,R=u;for(int k=i-1;k>=0&&(y[k]>0)==(y[i]>0);k--)L=max(L,fabs(y[k]));for(int k=i+1;k<m&&(y[k]>0)==(y[i]>0);k++)R=max(R,fabs(y[k]));
   best=max(best,1-u/min(L,R));}}
 return cnt+0.95*best;}
Sys rnd(const vector<int>&c){Sys s;d sp=1+6*U();int sty=g()%3;vector<d> pk;for(int i=0;i<N;i++)pk.push_back(sty==0?(i-(N-1)/2.0)*sp+G():G()*sp);shuffle(pk.begin(),pk.end(),g);int q=0;
 for(int n:c){vector<d> k(pk.begin()+q,pk.begin()+q+n);q+=n;if(sty!=2)sort(k.begin(),k.end());vector<d>a{0};for(d z:k)a.push_back(a.back()-z);d c0=exp(1.5*G());vector<d>f;for(int i=0;i<=n;i++)f.push_back(mode>=4&&mode<6?c0*i:G()*c0);s.la.push_back(a);s.f.push_back(f);}
 s.A=-T*0.9*U();s.B=-T*0.9*U();s.sA=s.sB=1;if(mode==6){s.sA=g()%2?1:-1;s.sB=g()%2?1:-1;}return s;}
Sys mut(Sys s,d h){int r=1+g()%3;while(r--){int j=g()%s.la.size();int u=g()%10;if(u<5){int i=g()%s.la[j].size();s.la[j][i]+=h*3*G();}
  else if(u<8||(mode!=4&&mode!=6)){if(mode==4||mode==5){d z=exp(h*G());for(d&x:s.f[j])x*=z;}else{int i=g()%s.f[j].size();s.f[j][i]+=h*G()*(0.1+fabs(s.f[j][i]));}}
  else if(u==8)s.A+=h*3*G();else s.B+=h*3*G();}return s;}
void dump(const Sys&s,const char*tag){printf("%s %d %d %d",tag,mode,N,(int)s.la.size());for(size_t j=0;j<s.la.size();j++){printf(" %d",(int)s.la[j].size()-1);for(d a:s.la[j])printf(" %.10g",a);for(d a:s.f[j])printf(" %.10g",a);}printf(" %d %.10g %d %.10g\n",s.sA,s.A,s.sB,s.B);}
int main(int c,char**v){N=atoi(v[1]);mode=atoi(v[2]);g.seed(atoi(v[3]));d sec=atof(v[4]);vector<int>cc;gen(N,N,cc);
 for(int q=0;q<GR;q++){d t=-T+2*T*q/(GR-1);for(int i=0;i<8;i++)X[q][i]=exp(i*t);}
 long ev=0,cl=0,over=0;for(auto&p:parts){auto t0=chrono::steady_clock::now();int mx=0,at=0;d bs=0;int kept=0;
  while(chrono::duration<d>(chrono::steady_clock::now()-t0).count()<sec/parts.size()){Sys s=rnd(p);d z=score(s);ev++;cl++;int st=0;
   while(st<400){Sys u=mut(s,exp(-4*U()));d y=score(u);ev++;if(y>z+1e-9)st=0;else st++;if(y>=z){z=y;s=u;}}
   score(s);bs=max(bs,z);if(cnt>bound()){over++;dump(s,"OVER");}if(cnt==bound())at++;if(cnt>mx)mx=cnt;if(cnt>=bound()-1&&kept<12){kept++;dump(s,"SYS");}}
  printf("RES mode %d N %d comp",mode,N);for(int n:p)printf(" %d",n);printf(" | max %d borne %d atteintes %d score %.3f\n",mx,bound(),at,bs);}
 printf("TOT mode %d N %d evals %ld montees %ld depassements_flottants %ld\n",mode,N,ev,cl,over);}
