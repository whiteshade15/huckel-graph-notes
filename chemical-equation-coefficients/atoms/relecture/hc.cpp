// simulated annealing on exp(Z^k/MZ^k), k=6..9, plus lemma objective |det|/bound ; also from-definition coefficient via order of random v
#include <bits/stdc++.h>
#include <omp.h>
using namespace std; typedef __int128 LL; typedef long long ll; typedef vector<vector<ll>> Mx;
ll det(vector<vector<LL>> a){int n=a.size(); if(!n)return 1; LL p=1;int sg=1;for(int i=0;i<n-1;i++){if(!a[i][i]){int j=i+1;while(j<n&&!a[j][i])j++;if(j==n)return 0;swap(a[i],a[j]);sg=-sg;}
 for(int r=i+1;r<n;r++)for(int c=i+1;c<n;c++)a[r][c]=(a[r][c]*a[i][i]-a[r][i]*a[i][c])/p;p=a[i][i];}return (ll)(sg*a[n-1][n-1]);}
// exponent via last invariant factor: smallest e with e*M^{-1} integral, using adjugate from fraction-free inverse
ll expo(const Mx&M,ll&d){int k=M.size();vector<vector<LL>> a(k,vector<LL>(2*k,0));for(int i=0;i<k;i++){for(int j=0;j<k;j++)a[i][j]=M[i][j];a[i][k+i]=1;}
 LL p=1;for(int i=0;i<k;i++){int j=i;while(j<k&&!a[j][i])j++;if(j==k){d=0;return 0;}if(j!=i){swap(a[i],a[j]);for(auto&x:a[i])x=-x;}
  for(int r=0;r<k;r++)if(r!=i){LL f=a[r][i];for(int c=0;c<2*k;c++)a[r][c]=(a[r][c]*a[i][i]-f*a[i][c])/p;} p=a[i][i];}
 d=(ll)(p<0?-p:p);ll g=d;for(int i=0;i<k;i++)for(int j=k;j<2*k;j++){LL x=a[i][j];g=__gcd(g,(ll)(x<0?-x:x));}return d/g;}
int main(int ac,char**av){int k=atoi(av[1]),s=atoi(av[2]);int runs=atoi(av[3]);ll steps=atoll(av[4]);double q=s-1;double F=s*pow(q,k-1);
 double B=0;ll bdet=0;int hit=0;ll viol=0; map<ll,int> fin; double lr[5]={0};ll nl=0,lv=0;
 #pragma omp parallel for schedule(dynamic)
 for(int R=0;R<runs;R++){mt19937_64 g(R*7919+k*31+s);auto rn=[&](int n){return (int)(g()%n);};auto U=[&]{return (g()>>11)*0x1p-53;};
  int mode=R%3; // 0: exp free; 1: lemma ratio, unit columns allowed ; 2: exp, no single-entry columns, coprime det forced by objective
  int u=mode==1?rn(4):0; Mx M(k,vector<ll>(k)); auto init=[&]{for(int j=0;j<k;j++){for(int i=0;i<k;i++)M[i][j]=0; if(j<u){M[rn(k)][j]=1;continue;} for(int t=0;t<s;t++)M[rn(k)][j]++;}};
  ll d,e; do{init();e=expo(M,d);}while(!d);
  auto conn=[&]{int reach=1;bool ch=1;while(ch){ch=0;for(int j=0;j<k;j++){int m=0;for(int i=0;i<k;i++)if(M[i][j])m|=1<<i;if((m&reach)&&(m&~reach)){reach|=m;ch=1;}}}return reach==(1<<k)-1;};
  auto val=[&](ll e,ll d)->double{ if(!d)return -1e9; if(mode!=1){ if(mode==2)for(int j=0;j<k;j++){int c=0;for(int i=0;i<k;i++)c+=M[i][j]>0;if(c<2)return -1e9;} return log((double)e);}
    int uu=0;bool df=0;for(int j=0;j<k;j++){int c=0,t=0;for(int i=0;i<k;i++){c+=M[i][j]>0;t+=M[i][j];}if(c==1){if(t!=1)return -1e9;uu++;}else if(t<s)df=1;}
    if(!conn())return -1e9; double ep=1/(q*q*q),la=(1-1/q)*(1+ep),b=uu==0?pow(q,k)*(df?1:1+ep):uu==1?pow(q,k-1)*(df?la:1):la*pow(q,k-uu);
    double r=d/b; 
    #pragma omp critical
    {nl++; int key=min(uu,2)*2+df; if(key==5)key=4; lr[key]=max(lr[key],r); if(r>1+1e-9)lv++;}
    return log(r);};
  double cur=val(e,d),best=cur;
  for(ll t=0;t<steps;t++){double T=0.6*(1-(double)t/steps)+0.02; Mx O=M; int nm=1+rn(2);
   for(int z=0;z<nm;z++){int j=rn(k);int a=rn(k),b=rn(k);int c=rn(10); if(c<6){if(M[a][j]>0){M[a][j]--;M[b][j]++;}} else if(c<7){int sm=0;for(int i=0;i<k;i++)sm+=M[i][j];if(sm>1&&M[a][j])M[a][j]--;} else if(c<8){int sm=0;for(int i=0;i<k;i++)sm+=M[i][j];if(sm<s)M[a][j]++;} else {for(int i=0;i<k;i++)M[i][j]=0;int A=1+rn(s);if(mode==1&&rn(2)){M[a][j]=1;}else{M[a][j]=A;M[b][j]+=s-A;}}}
   ll e2,d2;e2=expo(M,d2);double v=d2?val(e2,d2):-1e9; if(mode!=1&&e2>F+.5){
     #pragma omp atomic
     viol++; }
   if(v>=cur||(v>-1e8&&(cur<-1e8||U()<exp((v-cur)/T))))cur=v;else M=O; if(cur<-1e8&&d2)cur=v; if(cur>best)best=cur;}
  if(mode==1)continue;
  #pragma omp critical
  {ll bb=llround(exp(best)); if(mode==0){B=max(B,(double)bb);hit+=bb==(ll)F;} else bdet=max(bdet,bb);} }
 printf("k=%d s=%d formula=%.0f  best_exp(free)=%.0f reached_by=%d/%d  best_exp(all cols>=2 entries)=%lld (q^k=%.0f)  violations=%lld | lemma evals=%lld viol=%lld ratios a,a-def,b,b-def,c = %.4f %.4f %.4f %.4f %.4f\n",k,s,F,B,hit,(runs+2)/3,bdet,pow(q,k),viol,nl,lv,lr[0],lr[1],lr[2],lr[3],lr[4]);}
