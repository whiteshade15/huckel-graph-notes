// exhaustive over k-subsets of nonzero vectors of N^k, sum<=s: (star), S/N dichotomy, lemma
#include <bits/stdc++.h>
#include <omp.h>
using namespace std; typedef long long ll; typedef __int128 LL;
int k,s; vector<array<int,8>> C; vector<int> ms,sm;
ll det(vector<vector<ll>> a){int n=a.size(); if(!n) return 1; ll p=1;int sg=1;
 for(int i=0;i<n-1;i++){ if(!a[i][i]){int j=i+1;while(j<n&&!a[j][i])j++; if(j==n)return 0; swap(a[i],a[j]);sg=-sg;}
  for(int r=i+1;r<n;r++)for(int c=i+1;c<n;c++)a[r][c]=(a[r][c]*a[i][i]-a[r][i]*a[i][c])/p; p=a[i][i];} return sg*a[n-1][n-1];}
ll expo(const vector<int>&id){ // exponent = |det| / gcd(all (k-1)-minors)
 vector<vector<ll>> M(k,vector<ll>(k)); for(int i=0;i<k;i++)for(int j=0;j<k;j++)M[i][j]=C[id[j]][i];
 ll d=llabs(det(M)),g=0; for(int r=0;r<k;r++)for(int c=0;c<k;c++){vector<vector<ll>> m; for(int i=0;i<k;i++)if(i!=r){vector<ll> q;for(int j=0;j<k;j++)if(j!=c)q.push_back(M[i][j]);m.push_back(q);} g=__gcd(g,llabs(det(m)));}
 return d/g;}
ll q,Q[12];
struct R{ll best=0,cnt=0,bad=0; map<string,ll> lm; map<string,ll> bd;};
bool conn(const vector<int>&id,bool unitToo){ int reach=1,all=(1<<k)-1; bool ch=true; while(ch){ch=false; for(int i:id) if((ms[i]&reach)&&(ms[i]&~reach)){reach|=ms[i];ch=true;}} return reach==all;}
void leaf(vector<int>&id,ll d,R&r){ d=llabs(d); if(!d) return; r.cnt++;
 if(d>r.best){ll e=expo(id); if(e>r.best)r.best=e;}
 if(!conn(id,1)) return;
 // S/N
 if(d>Q[k]){ll e=expo(id); if(e>Q[k] && !(e%s==0 && e<=s*Q[k-1])){ r.bad++; }}
 // lemma
 if(s<3) return; int u=0;bool def=false; for(int i:id){ if(__builtin_popcount(ms[i])==1){ if(sm[i]!=1) return; u++;} else if(sm[i]<=q)def=true;}
 string key=(u==0?"a":u==1?"b":"c")+string(def?"-def":"-full"); 
 bool ok; LL A=(LL)d; ll q3=q*q*q;
 if(u==0) ok= def? d<=Q[k] : A*q3<=(LL)(q3+1)*Q[k];
 else if(u==1&&!def) ok= d<=Q[k-1];
 else ok= A*q3*q<=(LL)(q-1)*(q3+1)*Q[k-u];
 if(!ok) r.bd[key]++; string kk=key+" u="+to_string(u); auto&x=r.lm[kk]; x=max(x,d);}
void rec(vector<int>&id,int from,R&r){ int j=id.size();
 if(j==k-1){ // cofactors
  ll w[8]; for(int p=0;p<k;p++){vector<vector<ll>> m; for(int i=0;i<k;i++)if(i!=p){vector<ll> qv;for(int c:id)qv.push_back(C[c][i]);m.push_back(qv);} w[p]=det(m)*((p+k-1)%2?-1:1);}
  bool z=true;for(int p=0;p<k;p++)z&=!w[p]; if(z)return;
  for(int c=from;c<(int)C.size();c++){ll d=0;for(int p=0;p<k;p++)d+=w[p]*C[c][p]; if(d){id.push_back(c);leaf(id,d,r);id.pop_back();}}
  return;}
 for(int c=from;c<(int)C.size();c++){id.push_back(c);rec(id,c+1,r);id.pop_back();}}
int main(int ac,char**av){k=atoi(av[1]);s=atoi(av[2]);q=s-1;Q[0]=1;for(int i=1;i<12;i++)Q[i]=Q[i-1]*q;
 array<int,8> v{}; function<void(int,int)> g=[&](int i,int left){ if(i==k){ if(left<s){C.push_back(v);} return;} for(int x=0;x<=left;x++){v[i]=x;g(i+1,left-x);} v[i]=0;}; g(0,s);
 for(auto&c:C){int m=0,t=0;for(int i=0;i<k;i++){if(c[i])m|=1<<i;t+=c[i];}ms.push_back(m);sm.push_back(t);}
 R T; int N=C.size(); vector<pair<int,int>> jobs; if(k==1) for(int a=0;a<N;a++)jobs.push_back({a,-1}); else for(int a=0;a<N;a++)for(int b=a+1;b<N;b++)jobs.push_back({a,b});
 #pragma omp parallel
 {R r;
 #pragma omp for schedule(dynamic,1)
 for(int z=0;z<(int)jobs.size();z++){auto [a,b]=jobs[z]; vector<int> id{a}; if(k==1){leaf(id,C[a][0],r);continue;} id.push_back(b); if(k==2){leaf(id,(ll)C[a][0]*C[b][1]-(ll)C[a][1]*C[b][0],r);continue;} rec(id,b+1,r);}
 #pragma omp critical
 {T.best=max(T.best,r.best);T.cnt+=r.cnt;T.bad+=r.bad;for(auto&x:r.lm)T.lm[x.first]=max(T.lm[x.first],x.second);for(auto&x:r.bd)T.bd[x.first]+=x.second;}}
 printf("k=%d s=%d cols=%d nonsing=%lld maxexp=%lld formula=%lld %s SNviol=%lld lemviol=%zu |",k,s,N,T.cnt,T.best,s*Q[k-1],T.best==s*Q[k-1]?"OK":"DIFF",T.bad,T.bd.size());
 for(auto&x:T.lm)printf(" %s:%lld",x.first.c_str(),x.second); puts("");}
