// Reads graph6 on stdin. For each graph: total number of paths (single vertices included), each path once.
// Mode "min": prints per run the minimum and all minimisers. Mode "root": graphs with exactly one vertex of degree 2;
// prints for each graph (R = paths starting at that vertex, trivial included; T = total number of paths), the Pareto-minimal pairs.
#include <cstdio>
#include <cstring>
#include <iostream>
#include <string>
#include <vector>
#include <map>
using namespace std; typedef long long ll; int n; unsigned adj[32];
ll from(int v,unsigned used){ll c=1;unsigned a=adj[v]&~used;while(a){int w=__builtin_ctz(a);a&=a-1;c+=from(w,used|1u<<w);}return c;}
void rd(const string&s){n=s[0]-63;memset(adj,0,sizeof adj);int k=0;for(int j=1;j<n;j++)for(int i=0;i<j;i++,k++)if((s[1+k/6]-63)>>(5-k%6)&1){adj[i]|=1u<<j;adj[j]|=1u<<i;}}
int main(int c,char**v){string s;string mode=v[1];ll best=-1,cnt=0;vector<string>arg;map<pair<ll,ll>,string> P;
 while(getline(cin,s)){rd(s);cnt++;ll t=0;for(int i=0;i<n;i++)t+=from(i,1u<<i)-1;t=t/2+n;
  if(mode=="min"){if(best<0||t<best){best=t;arg.clear();}if(t==best)arg.push_back(s);}
  else{int r=-1;for(int i=0;i<n;i++)if(__builtin_popcount(adj[i])==2)r=i;ll R=from(r,1u<<r);
   bool dom=false;for(auto&p:P)if(p.first.first<=R&&p.first.second<=t){dom=true;break;}
   if(!dom){for(auto it=P.begin();it!=P.end();)if(it->first.first>=R&&it->first.second>=t)it=P.erase(it);else ++it;P[{R,t}]=s;}}}
 if(mode=="min"){printf("n=%d graphs=%lld min=%lld minimisers=%zu",n,cnt,best,arg.size());for(auto&x:arg)printf(" %s",x.c_str());puts("");}
 else{printf("m=%d graphs=%lld",n,cnt);for(auto&p:P)printf("  (R=%lld,T=%lld,%s)",p.first.first,p.first.second,p.second.c_str());puts("");}}
