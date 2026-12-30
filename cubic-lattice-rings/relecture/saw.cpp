// enumeration de tous les anneaux de Z^3 (site lexicographiquement minimal = origine), max des contacts
#include <bits/stdc++.h>
#include <thread>
#include <atomic>
using namespace std; const int L=48; int N; const int D[6]={1,-1,L,-L,L*L,-L*L};
struct S{ vector<char>o; vector<int>dist; long long cnt=0; int best=-1; int O; vector<int>path; 
 S():o(L*L*L,0),dist(L*L*L){O=(L/2)*(1+L+L*L); for(int i=0;i<L*L*L;i++){int x=i%L,y=i/L%L,z=i/L/L;dist[i]=abs(x-L/2)+abs(y-L/2)+abs(z-L/2);}}
 void go(int u,int k,int c){ // k sites places, u dernier ; c aretes induites
  if(k==N){ if(dist[u]==1){cnt++; best=max(best,c-N);} return;}
  for(int d:D){int v=u+d; if(v<=O||o[v]||dist[v]>N-k) continue; int e=0; for(int q:D)e+=o[v+q]; o[v]=1; go(v,k+1,c+e); o[v]=0;}}
};
void pre(S&s,int u,int k,int K,vector<int>&p,vector<vector<int>>&out){ if(k==K){out.push_back(p);return;} for(int d:D){int v=u+d; if(v<=s.O||s.o[v]||s.dist[v]>N-k)continue; s.o[v]=1;p.push_back(v);pre(s,v,k+1,K,p,out);p.pop_back();s.o[v]=0;}}
int main(int c,char**v){N=atoi(v[1]);S s0;s0.o[s0.O]=1;vector<vector<int>>T;vector<int>p;pre(s0,s0.O,1,min(N-1,6),p,T);atomic<size_t>nx{0};atomic<long long>tot{0};atomic<int>B{-1};vector<thread>th;
 for(int t=0;t<4;t++)th.emplace_back([&]{S s;s.o[s.O]=1;size_t i;while((i=nx++)<T.size()){int e=0;for(int w:T[i]){for(int q:D)e+=s.o[w+q];s.o[w]=1;} s.go(T[i].back(),T[i].size()+1,e);for(int w:T[i])s.o[w]=0;} tot+=s.cnt;int b=B;while(b<s.best&&!B.compare_exchange_weak(b,s.best));});
 for(auto&t:th)t.join(); printf("n=%d anneaux(par site)=%lld P3=%d\n",N,tot.load()/2,B.load());}
