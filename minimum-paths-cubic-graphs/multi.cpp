// stdin: "multig -T" output for cubic multigraphs on N vertices. Over the 2-edge-connected ones, prints
//  t = min total number of paths (vertices as ends, trivial paths included, parallel edges distinguished);
//  after subdividing one edge by a root r (m = N+1 vertices): min R = paths starting at r, min T = total number of paths.
#include <cstdio>
#include <vector>
#include <iostream>
#include <sstream>
#include <algorithm>
using namespace std; typedef long long ll; typedef vector<vector<int>> A;
ll S(const A&a,int u,unsigned used){ll c=1;for(int w:a[u])if(!(used>>w&1))c+=S(a,w,used|1u<<w);return c;}
bool conn(const A&g,int x,int y){int n=g.size();vector<int>s{0},seen(n);seen[0]=1;int c=1;while(s.size()){int u=s.back();s.pop_back();bool sk=false;for(int w:g[u]){if(!sk&&((u==x&&w==y)||(u==y&&w==x))){sk=true;continue;}if(!seen[w]){seen[w]=1;c++;s.push_back(w);}}}return c==n;}
int main(){string l;ll t=1e18,R=1e18,T=1e18,cnt=0;int N=0;while(getline(cin,l)){istringstream is(l);int n,e;is>>n>>e;N=n;A g(n);vector<pair<int,int>>E;for(int i=0;i<e;i++){int a,b,m;is>>a>>b>>m;while(m--){E.push_back({a,b});g[a].push_back(b);g[b].push_back(a);}}
 bool ok=true;for(auto&x:E)if(!conn(g,x.first,x.second)){ok=false;break;}if(!ok)continue;cnt++;
 ll z=0;for(int i=0;i<n;i++)z+=S(g,i,1u<<i)-1;t=min(t,z/2+n);
 for(auto&x:E){A h=g;h.push_back({x.first,x.second});*find(h[x.first].begin(),h[x.first].end(),x.second)=n;*find(h[x.second].begin(),h[x.second].end(),x.first)=n;R=min(R,S(h,n,1u<<n));if(n<=12){ll y=0;for(int i=0;i<=n;i++)y+=S(h,i,1u<<i)-1;T=min(T,y/2+n+1);}}}
 printf("N=%d multigraphs=%lld  t=%lld  R=%lld T=%lld\n",N,cnt,t,R,N<=12?T:-1);}
