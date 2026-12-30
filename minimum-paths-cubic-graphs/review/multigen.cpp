// Relecture indépendante. Engendre SANS geng/multig tous les multigraphes cubiques 2-connexes sans boucle
// (theta, puis insertion d'une arête entre deux arêtes, éventuellement la même), dédoublonnage par invariant de
// raffinement individualisé (les effectifs servent de contrôle). Donne t(N) = min T, puis racines : R min, T min,
// et pour les bouts simples (m=N+1) minima, nombre de réalisations, front de Pareto.
#include <bits/stdc++.h>
#include <thread>
using namespace std; typedef long long ll; typedef unsigned long long u64;
struct G{int n; signed char a[20][3];};
static u64 mix(u64 x){x^=x>>33;x*=0xff51afd7ed558ccdULL;x^=x>>33;x*=0xc4ceb9fe1a85ec53ULL;x^=x>>33;return x;}
u64 inv(const G&g){u64 tot=0;int n=g.n;for(int v=0;v<n;v++){u64 c[20],d[20];for(int i=0;i<n;i++)c[i]=i==v?7:3;
  for(int r=0;r<n/2+2;r++){for(int i=0;i<n;i++)d[i]=mix(c[i]*31+mix(c[g.a[i][0]])+mix(c[g.a[i][1]])+mix(c[g.a[i][2]]));memcpy(c,d,sizeof c);}
  u64 s=0;for(int i=0;i<n;i++)s+=mix(c[i]^0x9e37);tot+=mix(s+c[v]*17);}return tot;}
vector<pair<int,int>> edges(const G&g){vector<pair<int,int>>E;for(int i=0;i<g.n;i++)for(int j=0;j<3;j++)if(g.a[i][j]>i)E.push_back({i,g.a[i][j]});return E;}
void rep(G&g,int u,int o,int w){for(int j=0;j<3;j++)if(g.a[u][j]==o){g.a[u][j]=w;return;}abort();}
G ins(const G&g,pair<int,int>e,pair<int,int>f,bool same){G h=g;int x=g.n,y=x+1;h.n=x+2;
  if(same){rep(h,e.first,e.second,x);rep(h,e.second,e.first,y);h.a[x][0]=e.first;h.a[x][1]=y;h.a[x][2]=y;h.a[y][0]=e.second;h.a[y][1]=x;h.a[y][2]=x;}
  else{rep(h,e.first,e.second,x);rep(h,e.second,e.first,x);h.a[x][0]=e.first;h.a[x][1]=e.second;h.a[x][2]=y;
   rep(h,f.first,f.second,y);rep(h,f.second,f.first,y);h.a[y][0]=f.first;h.a[y][1]=f.second;h.a[y][2]=x;}return h;}
// graphe général : listes ; compte itératif des chemins issus de u
struct L{int n;int d[21];int a[21][3];};
ll go(const L&g,int u,unsigned s){ll c=1;for(int j=0;j<g.d[u];j++){int w=g.a[u][j];if(!(s>>w&1))c+=go(g,w,s|1u<<w);}return c;}
ll total(const L&g){ll z=0;for(int i=0;i<g.n;i++)z+=go(g,i,1u<<i);return (z+g.n)/2;}
L lst(const G&g){L h;h.n=g.n;for(int i=0;i<g.n;i++){h.d[i]=3;for(int j=0;j<3;j++)h.a[i][j]=g.a[i][j];}return h;}
int main(int c,char**v){int NM=atoi(v[1]);int NR=atoi(v[2]);
 G t;t.n=2;for(int j=0;j<3;j++){t.a[0][j]=1;t.a[1][j]=0;}vector<G>cur{t};const int P=4;
 for(int N=2;N<=NM;N+=2){
  if(N>2){vector<vector<pair<u64,G>>>out(P);vector<thread>th;for(int p=0;p<P;p++)th.emplace_back([&,p]{unordered_set<u64>loc;for(size_t i=p;i<cur.size();i+=P){auto E=edges(cur[i]);
     for(size_t x=0;x<E.size();x++)for(size_t y=x;y<E.size();y++){G h=ins(cur[i],E[x],E[y],x==y);u64 k=inv(h);if(loc.insert(k).second)out[p].push_back({k,h});}}});
    for(auto&q:th)q.join();unordered_set<u64>S;vector<G>nx;for(auto&o:out)for(auto&z:o)if(S.insert(z.first).second)nx.push_back(z.second);cur=nx;}
  vector<ll>tm(P,1e18),Rm(P,1e18),Tm(P,1e18);vector<map<pair<ll,ll>,int>>leaf(P);vector<thread>th;atomic<size_t>nx{0};
  for(int p=0;p<P;p++)th.emplace_back([&,p]{size_t i;while((i=nx++)<cur.size()){L h=lst(cur[i]);tm[p]=min(tm[p],total(h));if(N>NR||N<4)continue;
     set<pair<int,int>>seen;for(auto e:edges(cur[i])){if(!seen.insert(e).second)continue;L k=h;int r=N;k.n=N+1;k.d[r]=2;k.a[r][0]=e.first;k.a[r][1]=e.second;
       for(int j=0;j<3;j++)if(k.a[e.first][j]==e.second){k.a[e.first][j]=r;break;}for(int j=0;j<3;j++)if(k.a[e.second][j]==e.first){k.a[e.second][j]=r;break;}
       bool simple=true;for(int u=0;u<=N;u++)for(int j=0;j<k.d[u];j++)for(int l=0;l<j;l++)if(k.a[u][j]==k.a[u][l])simple=false;
       ll R=go(k,r,1u<<r);Rm[p]=min(Rm[p],R);if(N<=12||simple){ll T=total(k);Tm[p]=min(Tm[p],T);if(simple)leaf[p][{R,T}]++;}}}});
  for(auto&q:th)q.join();ll tt=*min_element(tm.begin(),tm.end()),RR=*min_element(Rm.begin(),Rm.end()),TT=*min_element(Tm.begin(),Tm.end());
  printf("N=%d multigraphes=%zu t=%lld",N,cur.size(),tt);if(N<=NR&&N>=4)printf(" R=%lld T%s=%lld",RR,N<=12?"":"(simples)",TT);puts("");
  if(N<=NR&&N>=4){map<pair<ll,ll>,int>A;for(auto&m:leaf)for(auto&x:m)A[x.first]+=x.second;if(A.size()){ll r=1e18,T=1e18;int nr=0,nt=0;for(auto&x:A){if(x.first.first<r)r=x.first.first,nr=0;if(x.first.first==r)nr+=x.second;if(x.first.second<T)T=x.first.second,nt=0;if(x.first.second==T)nt+=x.second;}
    printf("  bouts simples m=%d : R min=%lld (%d couples graphe/arete), T min=%lld (%d) ; Pareto :",N+1,r,nr,T,nt);ll b=1e18;for(auto&x:A)if(x.first.second<b){b=x.first.second;printf(" (%lld,%lld)",x.first.first,x.first.second);}if(N<=8){printf(" ; tous:");for(auto&x:A)printf(" (%lld,%lld)x%d",x.first.first,x.first.second,x.second);}puts("");}}
  fflush(stdout);}}
