// C60 = graphe de Cayley de A5 (g d'ordre 5, t involution, gt d'ordre 3). Ensembles independants de taille >= smin, a symetrie pres.
// 12 pentagones disjoints, au plus 2 sommets chacun => taille max 24.
#include <bits/stdc++.h>
using namespace std; typedef unsigned long long U; typedef array<int,5> Pm; typedef vector<int> V;
Pm mul(const Pm&a,const Pm&b){Pm c;for(int i=0;i<5;i++)c[i]=b[a[i]];return c;}
int n=60; vector<V> adj(60); vector<V> A; U nb[60];
int main(int c,char**v){ int smin=atoi(v[1]); Pm e{0,1,2,3,4},g{1,2,3,4,0}; Pm t; bool ok=false; Pm p=e; 
  do{ if(p==e||mul(p,p)!=e)continue; int inv=0;for(int i=0;i<5;i++)for(int j=0;j<i;j++)inv+=p[j]>p[i]; if(inv&1)continue; Pm q=mul(g,p); if(mul(q,mul(q,q))==e){t=p;ok=true;break;} }while(next_permutation(p.begin(),p.end())); assert(ok);
  map<Pm,int> id; vector<Pm> L{e}; id[e]=0; for(size_t i=0;i<L.size();i++) for(auto&s:{g,t}){Pm q=mul(L[i],s); if(!id.count(q)){id[q]=L.size();L.push_back(q);}} assert(L.size()==60);
  for(int i=0;i<60;i++){int a=id[mul(L[i],g)],b=id[mul(L[i],t)]; adj[i].push_back(a);adj[a].push_back(i);adj[i].push_back(b);} for(auto&x:adj)assert(x.size()==3);
  for(int i=0;i<60;i++){nb[i]=0;for(int w:adj[i])nb[i]|=1ULL<<w;}
  // automorphismes : image de 0 et de ses voisins, propagation
  { V f(60,-1); function<void(int,V&,U)> rec; V ord{0},par{-1}; U s=1; for(size_t i=0;i<ord.size();i++)for(int w:adj[ord[i]])if(!(s>>w&1)){s|=1ULL<<w;ord.push_back(w);par.push_back(ord[i]);}
    rec=[&](int i,V&f,U used){ if(i==60){A.push_back(f);return;} int x=ord[i]; V cd; if(par[i]<0){cd.resize(60);iota(cd.begin(),cd.end(),0);} else cd=adj[f[par[i]]]; for(int y:cd)if(!(used>>y&1)){bool k=true;for(int w:adj[x])if(f[w]>=0&&!(nb[y]>>f[w]&1)){k=false;break;} if(k){f[x]=y;rec(i+1,f,used|1ULL<<y);f[x]=-1;}} }; rec(0,f,0);} 
  fprintf(stderr,"automorphismes %zu\n",A.size()); assert(A.size()==120);
  vector<V> pent; {vector<char> s(60,0); for(int i=0;i<60;i++)if(!s[i]){V q;Pm x=L[i];for(int k=0;k<5;k++){int j=id[x];q.push_back(j);s[j]=1;x=mul(x,g);}pent.push_back(q);}} assert(pent.size()==12);
  // ordonner les pentagones de proche en proche
  for(int i=1;i<12;i++){int best=i,bs=-1;for(int j=i;j<12;j++){int k=0;for(int a:pent[j])for(int l=0;l<i;l++)for(int b:pent[l])k+=nb[a]>>b&1; if(k>bs){bs=k;best=j;}}swap(pent[i],pent[best]);}
  map<int,long> raw; map<int,set<U>> orb; map<int,map<U,int>> osz;
  function<void(int,U,U,int)> rec=[&](int i,U I,U bl,int def){ if(def<0)return; if(i==12){int z=__builtin_popcountll(I);raw[z]++; U m=~0ULL; for(auto&f:A){U q=0;U x=I;while(x){int a=__builtin_ctzll(x);x&=x-1;q|=1ULL<<f[a];}m=min(m,q);} orb[z].insert(m);return;}
    auto&p=pent[i]; for(int a=0;a<5;a++){ if(bl>>p[a]&1)continue; rec(i+1,I|1ULL<<p[a],bl|nb[p[a]],def-1); for(int b=a+2;b<5;b++)if(!(a==0&&b==4)&&!(bl>>p[b]&1))rec(i+1,I|1ULL<<p[a]|1ULL<<p[b],bl|nb[p[a]]|nb[p[b]],def);} rec(i+1,I,bl,def-2);};
  rec(0,0,0,24-smin); for(auto&x:raw)fprintf(stderr,"taille %d : %ld bruts, %zu orbites\n",x.first,x.second,orb[x.first].size());
  for(int i=0;i<60;i++)for(int w:adj[i])if(i<w)printf("E %d %d\n",i,w); for(auto&x:orb)for(U u:x.second)printf("I %d %llu\n",x.first,u);
}
