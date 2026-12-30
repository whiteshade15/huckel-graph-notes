// independent brute force: H(s;w) from definition
#include <bits/stdc++.h>
using namespace std; typedef long long ll; typedef vector<int> V;
// realisability built by direct graph search (memo on sorted degree multiset): remove largest vertex, distribute its bonds;
// connectivity handled by tracking blobs: state = multiset of (remaining valences) where merged blob is a multiset -> do contraction:
// contraction test: blob graph: union two fragments. Fragment = free valence multiset (as total free + maxfree).
// For the wide runs the criterion is used, checked separately in lem1.py
bool ok(const V&c,const V&w){ll W=0,N=0,m=0;for(size_t i=0;i<c.size();i++)if(c[i]){W+=(ll)w[i]*c[i];N+=c[i];m=max<ll>(m,w[i]);}return N>=2&&!(W&1)&&W>=2*(N-1)&&2*m<=W;}
void gen(int k,int s,const V&w,V&c,int i,int left,vector<V>&S){if(i==k){if(ok(c,w))S.push_back(c);return;}for(int x=0;x<=left;x++){c[i]=x;gen(k,s,w,c,i+1,left-x,S);}c[i]=0;}
int k;
ll detn(vector<const V*>&c){ // recursive laplace by columns/rows for k<=4
  int n=c.size(); auto A=[&](int r,int j)->ll{return (*c[j])[r];};
  if(n==1)return A(0,0); if(n==2)return A(0,0)*A(1,1)-A(1,0)*A(0,1);
  if(n==3)return A(0,0)*(A(1,1)*A(2,2)-A(2,1)*A(1,2))-A(0,1)*(A(1,0)*A(2,2)-A(2,0)*A(1,2))+A(0,2)*(A(1,0)*A(2,1)-A(2,0)*A(1,1));
  ll d=0; // 4: complementary 2x2 minors on rows 01/23
  static const int P[6][5]={{0,1,2,3,1},{0,2,1,3,-1},{0,3,1,2,1},{1,2,0,3,1},{1,3,0,2,-1},{2,3,0,1,1}};
  for(auto&p:P)d+=p[4]*(A(0,p[0])*A(1,p[1])-A(1,p[0])*A(0,p[1]))*(A(2,p[2])*A(3,p[3])-A(3,p[2])*A(2,p[3]));return d;}
ll solve(const vector<V>&S,vector<V>*arg=nullptr){int n=S.size();ll best=n?1:0;
 #pragma omp parallel for schedule(dynamic)
 for(int f=0;f<n;f++){ll lb=1;vector<int>id{f};vector<V> la;
  function<void(int)>rec=[&](int st){if((int)id.size()==k+1){ll g=0,m=0;for(int o=0;o<=k;o++){vector<const V*>c;for(int j=0;j<=k;j++)if(j!=o)c.push_back(&S[id[j]]);ll d=llabs(detn(c));g=__gcd(g,d);m=max(m,d);}
     if(g&&m/g>lb){lb=m/g;la.clear();for(int j:id)la.push_back(S[j]);}return;}
   for(int j=st;j<n;j++){id.push_back(j);rec(j+1);id.pop_back();}};rec(f+1);
  #pragma omp critical
  if(lb>best){best=lb;if(arg)*arg=la;}}
 return best;}
int main(int ac,char**av){k=atoi(av[1]);int s0=atoi(av[2]),s1=atoi(av[3]);string mode=av[4]; vector<V> Ws;
 vector<int> pool;for(int i=5;i<ac;i++)pool.push_back(atoi(av[i]));
 // all multisets from pool
 V c;function<void(int)>r=[&](int i){if((int)c.size()==k){Ws.push_back(c);return;}for(size_t j=i;j<pool.size();j++){c.push_back(pool[j]);r(j);c.pop_back();}};r(0);
 for(int s=s0;s<=s1;s++){map<vector<V>,ll> memo;map<string,int> cnt;map<string,set<string>> ex;ll qk=1;for(int i=1;i<k;i++)qk*=s-1;ll full=s*qk;ll sp=s&~1,f4=sp;for(int i=1;i<k;i++)f4*=sp-1;f4/=2;
  for(auto&w:Ws){vector<V>S;V c(k,0);gen(k,s,w,c,0,s,S);auto it=memo.find(S);ll h;if(it!=memo.end())h=it->second;else memo[S]=h=solve(S);
   int odd=0,mo=0,me=0;for(int x:w){if(x&1){odd++;mo=x;}else me=max(me,x);}
   string t; bool good=true;
   if(odd==0){t="alleven";good=h==full;}
   else if(odd==k){t="allodd";good= s<4? h<=full/2 : h==f4;}
   else if(odd==1&&(s%2==0||me<=(s-1)*mo)){t="oneodd";good=2*h==full;}
   else if(odd==1){t="oneodd_gap";good=2*h==full;}
   else {t="mixed";good=2*h==full;}
   if(2*h>full&&odd)printf("VIOLATION of upper bound s=%d h=%lld\n",s,h);
   cnt[t+(good?" reached":" NOTreached")]++;
   if(!good|| (t=="mixed")){string z;for(int x:w)z+=to_string(x)+",";ex[t+(good?" reached":" NOTreached")].insert(z+"->"+to_string(h)+"/"+to_string(full/2)+(full%2?".5":""));}
  }
  printf("k=%d s=%d distinct sets %zu:",k,s,memo.size());for(auto&p:cnt)printf(" [%s %d]",p.first.c_str(),p.second);puts("");
  for(auto&p:ex){printf("   %s:",p.first.c_str());int i=0;for(auto&z:p.second){if(i++>=12)break;printf(" %s",z.c_str());}puts("");}fflush(stdout);}
}
