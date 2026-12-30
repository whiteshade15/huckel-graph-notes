// Relecture independante (aucun solveur, aucun code de l'auteur).
// usage: verif dodeca|cube K : enumere TOUTES les partitions etiquetees-orientees des aretes en <= K classes
// (sans supposer que les classes sont des etoiles : la compatibilite par paires est testee par recollement + isomorphisme maison),
// puis teste le scenario 3 par DFS entier sur les multi-ensembles equilibres et par enumeration de tous les recollements.
#include <bits/stdc++.h>
using namespace std; typedef vector<int> V; typedef pair<int,int> P;
int n,m; vector<P> E; vector<V> adj; vector<V> A; // graphe, automorphismes
vector<V> order_; V par;
struct M{ // homomorphisme injectif G->H (memes degres, memes nb d'aretes => isomorphisme)
  const vector<V>&g; const vector<V>&h; V f; vector<char> used; V ord,p; vector<V> back; bool all; vector<V> out;
  M(const vector<V>&g,const vector<V>&h,bool all):g(g),h(h),f(g.size(),-1),used(g.size(),0),all(all){
    int n=g.size(); vector<char> s(n,0); p.assign(n,-1); ord.push_back(0); s[0]=1;
    for(int i=0;i<(int)ord.size();i++) for(int w:g[ord[i]]) if(!s[w]){s[w]=1;p[w]=ord[i];ord.push_back(w);}
    assert((int)ord.size()==n); }
  bool rec(int i){ if(i==(int)ord.size()){ if(all){out.push_back(f);return false;} return true;}
    int v=ord[i]; V c; if(p[v]<0){for(int x=0;x<(int)h.size();x++)c.push_back(x);} else c=h[f[p[v]]];
    for(int x:c) if(!used[x]&&h[x].size()==g[v].size()){ bool ok=true; for(int w:g[v]) if(f[w]>=0&&find(h[x].begin(),h[x].end(),f[w])==h[x].end()){ok=false;break;}
      if(ok){f[v]=x;used[x]=1; if(rec(i+1))return true; f[v]=-1;used[x]=0;} } return false; } };
bool iso(const vector<P>&ed){ if((int)ed.size()!=m) return false; vector<V> h(n);
  for(auto&e:ed){ if(e.first==e.second) return false; if(find(h[e.first].begin(),h[e.first].end(),e.second)!=h[e.first].end()) return false; h[e.first].push_back(e.second);h[e.second].push_back(e.first);}
  M x(adj,h,false); return x.rec(0); }
int src(int a){return a&1?E[a/2].second:E[a/2].first;} int dst(int a){return a&1?E[a/2].first:E[a/2].second;}
vector<vector<char>> comp;
struct Pot{ int k; vector<V> T; V rep,cntT; }; // T[j][l] = coef signe
// --- test du scenario 3
struct Res{int bad; int size; long nsol20; bool unit;};
struct Test{ int k; vector<vector<V>> tile; // tuiles distinctes : liste (label,signe)
  vector<V> z; vector<V> mx,mn; V last; V r; V imb; int nt; int N; int minbad=1e9; bool other=false; long ns=0; bool unit=true; vector<int> mult; long nm=0; bool stop=true; int minsize=1e9;
  void leaf(int tot){ if(tot==0) return; minsize=min(minsize,tot); if(tot<N){minbad=min(minbad,tot);return;} ns++; if(r!=mult) unit=false;
    vector<V> pl(k),mi(k); int v=0; for(int j=0;j<nt;j++) for(int c=0;c<r[j];c++,v++) for(int l=0;l<k;l++){ for(int q=0;q<z[j][l];q++) pl[l].push_back(v); for(int q=0;q<-z[j][l];q++) mi[l].push_back(v);} 
    vector<P> ed; match(0,pl,mi,ed); }
  void match(int l,vector<V>&pl,vector<V>&mi,vector<P>&ed){ if(other) return; if(l==k){ nm++; if(!iso(ed)) other=true; return; }
    V q=mi[l]; sort(q.begin(),q.end()); do{ size_t s=ed.size(); for(size_t i=0;i<q.size();i++) ed.push_back({pl[l][i],q[i]}); match(l+1,pl,mi,ed); ed.resize(s);} while(!other&&next_permutation(q.begin(),q.end())); }
  void dfs(int j,int tot){ if(stop&&(minbad<N||other)) return; if(j==nt){ for(int x:imb) if(x) return; leaf(tot); return; }
    int B=N-tot; for(int l=0;l<k;l++) if(imb[l]+mx[j][l]*B<0||imb[l]+mn[j][l]*B>0) return;
    for(int c=0;c<=B;c++){ r[j]=c; dfs(j+1,tot+c); for(int l=0;l<k;l++) imb[l]+=z[j][l]; } for(int l=0;l<k;l++) imb[l]-=(B+1)*z[j][l]; r[j]=0; }
  void run(const vector<V>&cls){ k=cls.size(); N=n; vector<V> t(n,V(k,0)); for(int l=0;l<k;l++) for(int a:cls[l]){ t[src(a)][l]++; t[dst(a)][l]--; assert(true);} 
    // une tuile contenant a et â (coef net nul) serait mal codee par z : exclue car comp refuse u->v,v->w
    map<V,int> cnt; V seq; vector<char> s(n,0); deque<int> d{0}; s[0]=1; while(!d.empty()){int v=d.front();d.pop_front();seq.push_back(v);for(int w:adj[v])if(!s[w]){s[w]=1;d.push_back(w);}}
    for(int v:seq){ if(!cnt.count(t[v])) z.push_back(t[v]); cnt[t[v]]++; } nt=z.size(); for(auto&x:z) mult.push_back(cnt[x]);
    mx.assign(nt+1,V(k,0)); mn=mx; for(int j=nt-1;j>=0;j--) for(int l=0;l<k;l++){mx[j][l]=max(mx[j+1][l],z[j][l]);mn[j][l]=min(mn[j+1][l],z[j][l]);}
    r.assign(nt,0); imb.assign(k,0); dfs(0,0); } };
int K; vector<V> cur; vector<vector<V>> found; long nodes=0; int S;
void rec(int e){ nodes++; if(e==m){found.push_back(cur);return;}
  // borne : aretes restantes qui n'entrent dans aucune classe ouverte
  int need=0; for(int f=e;f<m;f++){ bool ok=false; for(auto&c:cur){ if((int)c.size()>=S) continue; for(int o=0;o<2&&!ok;o++){ bool g=true; for(int a:c) if(!comp[a][2*f+o]){g=false;break;} ok=g;} if(ok)break;} need+=!ok; }
  if((int)cur.size()+(need+S-1)/S>K) return;
  for(size_t i=0;i<cur.size();i++) for(int o=0;o<2;o++){ int a=2*e+o; bool g=true; for(int b:cur[i]) if(!comp[a][b]){g=false;break;} if(!g) continue; cur[i].push_back(a); rec(e+1); cur[i].pop_back(); }
  if((int)cur.size()<K){ cur.push_back({2*e}); rec(e+1); cur.pop_back(); } }
map<P,int> id; int arc(int u,int v){ return id[{u,v}]; }
vector<V> norm(vector<V> c){ for(auto&x:c){ V y; for(int a:x) y.push_back(a^1); sort(x.begin(),x.end()); sort(y.begin(),y.end()); x=min(x,y);} sort(c.begin(),c.end()); return c; }
vector<V> img(const vector<V>&c,const V&f){ vector<V> r=c; for(auto&x:r) for(int&a:x) a=arc(f[src(a)],f[dst(a)]); return norm(r); }
int main(int c,char**v){ string g=v[1]; K=atoi(v[2]);
  if(g=="cube"){ n=8; for(int a=0;a<8;a++)for(int b=0;b<3;b++) if(!(a>>b&1)) E.push_back({a,a|1<<b}); }
  else { n=20; auto ad=[&](int a,int b){E.push_back({min(a,b),max(a,b)});}; // GP(10,2), numerotation propre
    for(int i=0;i<10;i++){ ad(i,(i+1)%10); ad(i,10+i); ad(10+i,10+(i+2)%10);} }
  sort(E.begin(),E.end()); m=E.size(); adj.assign(n,V()); for(auto&e:E){adj[e.first].push_back(e.second);adj[e.second].push_back(e.first);} 
  for(int e=0;e<m;e++){id[E[e]]=2*e; id[{E[e].second,E[e].first}]=2*e+1;}
  M au(adj,adj,true); au.rec(0); A=au.out; printf("%s n=%d m=%d aut=%zu\n",v[1],n,m,A.size());
  comp.assign(2*m,vector<char>(2*m,0)); int nonstar=0; for(int a=0;a<2*m;a++)for(int b=0;b<2*m;b++) if(a/2!=b/2){ vector<P> ed; for(int e=0;e<m;e++) if(e!=a/2&&e!=b/2) ed.push_back(E[e]); ed.push_back({src(a),dst(b)}); ed.push_back({src(b),dst(a)}); comp[a][b]=iso(ed); bool st=src(a)==src(b)||dst(a)==dst(b); assert(!st||comp[a][b]); if(comp[a][b]&&!st) nonstar++; }
  printf("paires orientees compatibles hors etoile : %d\n",nonstar);
  // taille max d'une clique compatible
  S=1; { function<void(V&,int)> q=[&](V&cl,int s){S=max(S,(int)cl.size()); for(int a=s;a<2*m;a++){bool ok=true;for(int b:cl)if(a/2==b/2||!comp[a][b])ok=false; if(ok){cl.push_back(a);q(cl,a+1);cl.pop_back();}}}; V cl; q(cl,0);} printf("taille max de classe %d\n",S);
  rec(0); map<int,long> bysz; for(auto&x:found) bysz[x.size()]++; for(auto&x:bysz) printf("partitions brutes a %d classes : %ld\n",x.first,x.second); printf("noeuds %ld\n",nodes); fflush(stdout);
  map<vector<V>,vector<vector<V>>> orb; set<vector<V>> cand; long good=0; map<int,long> gs; map<string,long> why;
  for(auto&x:found){ Test t; t.run(x); bool ok=t.minbad>=n&&!t.other; why[to_string(x.size())+(ok?" valide":t.minbad<n?" petit":" autre")]++;
    vector<V> b; bool first=true; for(auto&f:A){auto y=img(x,f); if(first||y<b){b=y;first=false;}} cand.insert(b); if(ok){good++; gs[x.size()]++; orb[b].push_back(norm(x));} }
  for(auto&x:why) printf("  %s : %ld\n",x.first.c_str(),x.second);
  printf("orbites candidates %zu ; brutes valides %ld ; orbites valides %zu\n",cand.size(),good,orb.size());
  // groupe des rotations : sous-groupe d'indice 2 (carres)
  map<int,map<vector<V>,int>> dummy; set<V> rot; { for(auto&f:A) if(1){V q(n);for(int i=0;i<n;i++)q[i]=f[f[i]]; rot.insert(q);} bool gr=true; while(gr){gr=false; vector<V> R(rot.begin(),rot.end()); for(auto&a:R)for(auto&b:R){V q(n);for(int i=0;i<n;i++)q[i]=a[b[i]]; if(rot.insert(q).second)gr=true;}} } printf("sous-groupe engendre par les carres : %zu\n",rot.size());
  int tot=0; for(auto&o:orb){ const auto&x=o.first; int st=0,sr=0; for(auto&f:A) if(img(x,f)==x){st++; if(rot.count(f)) sr++;} set<vector<V>> dist(o.second.begin(),o.second.end()); assert((int)dist.size()*st==(int)A.size()); int chir=(st==sr)?2:1; tot+=chir;
    Test t; t.stop=false; t.run(x); set<int> cen; int sizes[4]={0,0,0,0}; for(auto&cl:x) if(cl.size()<4) sizes[cl.size()]++; 
    printf("valide k=%zu tuiles=%d stab=%d orbite=%zu enantiomeres=%d min=%d solutions(n)=%ld recollements=%ld seule_solution_canonique=%d tailles1/2/3=%d/%d/%d :",x.size(),t.nt,st,dist.size(),chir,t.minsize,t.ns,t.nm,(int)(t.ns==1&&t.unit),sizes[1],sizes[2],sizes[3]);
    for(auto&cl:x){printf(" ");for(int a:cl)printf("%d>%d,",src(a),dst(a));} puts(""); }
  printf("total a rotation pres %d\n",tot);
  if(g=="cube"){ // pots a isomorphisme pres (Def. 3 de 2210.15295)
    map<int,set<vector<V>>> pots; for(auto&o:orb){ auto&x=o.first; int k=x.size(); vector<V> t(n,V(k,0)); for(int l=0;l<k;l++)for(int a:x[l]){t[src(a)][l]++;t[dst(a)][l]--;} set<V> T(t.begin(),t.end()); vector<V> best; V p(k); iota(p.begin(),p.end(),0); do for(int s=0;s<1<<k;s++){ vector<V> q; for(auto&y:T){V w(k);for(int l=0;l<k;l++)w[p[l]]=(s>>l&1)?-y[l]:y[l]; q.push_back(w);} sort(q.begin(),q.end()); if(best.empty()||q<best)best=q; } while(next_permutation(p.begin(),p.end())); pots[T.size()*100+k].insert(best);} for(auto&x:pots) printf("pots non isomorphes : %d tuiles, %d liaisons : %zu\n",x.first/100,x.first%100,x.second.size()); }
}
