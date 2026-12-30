// recuit : mode 0 composition fixe (echanges), mode 1 libre avec cout 10h+muten*P
#include <bits/stdc++.h>
using namespace std; int main(int c,char**v){int n,m,cells;double sec=atof(v[1]);int mode=atoi(v[2]),mu=atoi(v[3]);unsigned seed=atoi(v[4]);cin>>n>>m>>cells;vector<vector<int>>N(n);vector<int>loop(n,0);while(m--){int a,b;cin>>a>>b;if(a==b){loop[a]++;}else{N[a].push_back(b);N[b].push_back(a);}}
 mt19937_64 R(seed);auto U=[&]{return (R()>>11)*0x1p-53;};vector<char>x(n);long best=1L<<60,bh=0,bp=0;int runs=0,hit=0;auto t0=chrono::steady_clock::now();auto el=[&]{return chrono::duration<double>(chrono::steady_clock::now()-t0).count();};
 int target=19*cells;long sweeps=300;while(el()<sec){runs++;fill(x.begin(),x.end(),0);if(mode==0){vector<int>p(n);iota(p.begin(),p.end(),0);shuffle(p.begin(),p.end(),R);for(int i=0;i<target;i++)x[p[i]]=1;}else for(auto&q:x)q=U()<.42;
  long h=0;for(int i=0;i<n;i++){h+=2*loop[i];for(int j:N[i])h+=x[i]==x[j];}h/=2;long P=accumulate(x.begin(),x.end(),0L);long cb=1L<<60;
  for(long s=0;s<sweeps;s++){double T=1.2*pow(.1,(double)s/sweeps);for(int k=0;k<n;k++){int i=R()%n;auto dl=[&](int i){int d=0;for(int j:N[i])d+=x[i]==x[j]?-1:1;return d;};
    if(mode==1){int d=dl(i);double dc=d+mu/10.*(x[i]?-1:1);if(dc<=0||U()<exp(-dc/T)){h+=d;P+=x[i]?-1:1;x[i]^=1;}}
    else{int j=R()%n;if(U()<.5&&N[i].size())j=N[i][R()%N[i].size()];if(x[i]==x[j])continue;int d=dl(i);x[i]^=1;int e=dl(j);x[j]^=1;if(d+e<=0||U()<exp(-(d+e)/T))h+=d+e;else{x[i]^=1;x[j]^=1;}}
    long co=mode?10*h+mu*P:10*h;if(co<cb)cb=co;if(co<best){best=co;bh=h;bp=P;}}}
  sweeps=min(sweeps*2,20000L);}
 printf("n=%d runs=%d best cout/maille=%.4f h=%.4f P=%.4f\n",cells,runs,best/10./cells,(double)bh/cells,(double)bp/cells);}
