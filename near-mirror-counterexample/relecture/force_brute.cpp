// Test independant des theoremes 2 et 3. Fullerenes par spirales (dual), dedoublonnes par code canonique.
// compiler : g++ -O2 -std=c++17 -o /tmp/fb force_brute.cpp
// usage: ./fb nmin nmax ipr(0/1) force(0/1)
// Pour chaque F, toute liaison e basculable (tailles) et tout iso psi:F_e->F :
//   suite g_k=psi^k({C,D}) jusqu'a {A,B} ; T'=T-{g_k} connexe ? nb de cordes par region ; ordre ; orientation.
// Si F est sans symetrie et force=1 : tous les automorphismes partiels de deficience 1 et 2 (graphe abstrait), compares aux bascules.
#include <bits/stdc++.h>
using namespace std; typedef vector<int> V; typedef vector<V> R; typedef pair<int,int> P;
static P pr(int a,int b){return a<b?P(a,b):P(b,a);}
struct St{int nf; vector<P> E; deque<P> b;};
bool addf(St&s,int k,int d,bool last){
  if(last){ if((int)s.b.size()!=d) return false; for(auto&x:s.b){ if(x.second!=1) return false; s.E.push_back({x.first,k}); } return true; }
  int rem=d; auto con=[&](bool back){ P&x=back?s.b.back():s.b.front(); if(rem<=0||x.second<=0) return false; x.second--; rem--; s.E.push_back({x.first,k}); return true;};
  if(s.b.size()<2) return false;
  if(!con(true)||!con(false)) return false;
  while(s.b.back().second==0){ s.b.pop_back(); if(s.b.size()<2||!con(true)) return false; }
  while(s.b.front().second==0){ s.b.pop_front(); if(s.b.size()<2||!con(false)) return false; }
  if(rem<=0) return false; s.b.push_back({k,rem}); return true; }
bool embed(int nf,const vector<P>&E,R&rot){
  if((int)E.size()!=3*nf-6) return false; vector<set<int>> A(nf); for(auto&e:E){ if(e.first==e.second||!A[e.first].insert(e.second).second) return false; A[e.second].insert(e.first);}
  rot.assign(nf,V()); for(int v=0;v<nf;v++){ V c{*A[v].begin()}; int p=-1; while(1){ int nx=-1,cn=0; for(int w:A[v]) if(A[c.back()].count(w)){cn++; if(w!=p&&nx<0) nx=w;} if(cn!=2) return false; p=c.back(); if(nx==c[0]) break; c.push_back(nx); if(c.size()>6) return false;} if(c.size()!=A[v].size()) return false; rot[v]=c; }
  vector<char> s(nf,0); s[0]=1; V q{0}; for(size_t h=0;h<q.size();h++){ int v=q[h]; V&c=rot[v]; for(size_t i=0;i<c.size();i++){ int w=c[i],nx=c[(i+1)%c.size()]; V&r=rot[w]; size_t j=find(r.begin(),r.end(),nx)-r.begin(); bool ok=r[(j+1)%r.size()]==v; if(s[w]){ if(!ok) return false;} else { if(!ok) reverse(r.begin(),r.end()); s[w]=1; q.push_back(w);} } }
  return (int)q.size()==nf; }
// parcours : code et numerotation a partir d'un drapeau
void code(const R&r,int u,int j,int s,V&cd,V&lab){ int n=r.size(); V num(n,-1),st(n); lab.clear(); cd.clear(); num[u]=0; st[u]=j; lab.push_back(u);
  for(int h=0;h<(int)lab.size();h++){ int x=lab[h],D=r[x].size(); cd.push_back(-D); for(int t=0;t<D;t++){ int y=r[x][((st[x]+s*t)%D+D)%D]; if(num[y]<0){ num[y]=lab.size(); lab.push_back(y); st[y]=find(r[y].begin(),r[y].end(),x)-r[y].begin(); } cd.push_back(num[y]); } } }
V canon(const R&r){ V b,c,l; for(int u=0;u<(int)r.size();u++) if(r[u].size()==5) for(int j=0;j<5;j++) for(int s:{1,-1}){ code(r,u,j,s,c,l); if(b.empty()||c<b) b=c; } return b; }
vector<pair<int,V>> isos(const R&X,const R&Y){ vector<pair<int,V>> o; int u=0; while(X[u].size()!=5)u++; V c,l,c2,l2; code(X,u,0,1,c,l); for(int v=0;v<(int)Y.size();v++) if(Y[v].size()==5) for(int j=0;j<5;j++) for(int s:{1,-1}){ code(Y,v,j,s,c2,l2); if(c==c2){ V m(X.size()); for(size_t i=0;i<l.size();i++) m[l[i]]=l2[i]; o.push_back({s,m}); } } return o; }
R flip(const R&r0,int A,int B,int C,int D){ R r=r0; auto er=[&](int x,int y){r[x].erase(find(r[x].begin(),r[x].end(),y));}; er(A,B);er(B,A); auto in=[&](int x,int y){ V&v=r[x]; int i=find(v.begin(),v.end(),A)-v.begin(),j=find(v.begin(),v.end(),B)-v.begin(); int k=abs(i-j)==1?max(i,j):0; v.insert(v.begin()+k,y);}; in(C,D); in(D,C); return r; }
struct Cub{int n; vector<array<int,3>> a; map<array<int,3>,int> id; vector<array<int,3>> tri;};
Cub primal(const R&r){ Cub c; for(int v=0;v<(int)r.size();v++) for(size_t i=0;i<r[v].size();i++){ array<int,3> t{v,r[v][i],r[v][(i+1)%r[v].size()]}; sort(t.begin(),t.end()); if(c.id.emplace(t,c.id.size()).second) c.tri.push_back(t);} c.n=c.tri.size(); c.a.resize(c.n); map<P,V> e; for(int i=0;i<c.n;i++){ auto t=c.tri[i]; e[pr(t[0],t[1])].push_back(i); e[pr(t[0],t[2])].push_back(i); e[pr(t[1],t[2])].push_back(i);} V k(c.n,0); for(auto&x:e){ int p=x.second[0],q=x.second[1]; c.a[p][k[p]++]=q; c.a[q][k[q]++]=p;} return c; }
typedef unsigned long long U; U mix(U x){x^=x>>31;x*=0x9E3779B97F4A7C15ULL;x^=x>>29;x*=0xBF58476D1CE4E5B9ULL;return x^(x>>32);}
struct Del{ V S; vector<U> c; vector<U> key; };
Del wl(const Cub&F,V S){ int n=F.n; Del d; d.S=S; vector<char> in(n,1); for(int s:S) in[s]=0; vector<U> c(n,1); for(int s:S)c[s]=0; for(int t=0;t<14;t++){ vector<U> e(n,0); for(int v=0;v<n;v++) if(in[v]){ U s=0; for(int w:F.a[v]) if(in[w]) s+=mix(c[w]); e[v]=mix(c[v]*3+mix(s)+7); } c=e; } d.c=c; for(int v=0;v<n;v++) if(in[v]) d.key.push_back(c[v]); sort(d.key.begin(),d.key.end()); return d; }
void bt(const Cub&F,const Del&X,const Del&Y,vector<pair<V,V>>&out){ int n=F.n; auto inX=[&](int v){return find(X.S.begin(),X.S.end(),v)==X.S.end();}; auto inY=[&](int v){return find(Y.S.begin(),Y.S.end(),v)==Y.S.end();}; vector<vector<char>> A(n,vector<char>(n,0)); for(int v=0;v<n;v++) for(int w:F.a[v])A[v][w]=1;
  V ord,par; vector<char> s(n,0); for(int r=0;r<n;r++) if(inX(r)&&!s[r]){ s[r]=1; ord.push_back(r); par.push_back(-1); for(size_t h=ord.size()-1;h<ord.size();h++) for(int w:F.a[ord[h]]) if(inX(w)&&!s[w]){s[w]=1;ord.push_back(w);par.push_back(ord[h]);} }
  V m(n,-1); vector<char> us(n,0); function<void(size_t)> rec=[&](size_t i){ if(i==ord.size()){ bool triv=true; for(int v:ord) triv&=m[v]==v; if(!triv) out.push_back({X.S,m}); return; } int v=ord[i]; V cand; if(par[i]<0){ for(int w=0;w<n;w++) cand.push_back(w);} else for(int w:F.a[m[par[i]]]) cand.push_back(w);
    for(int w:cand) if(inY(w)&&!us[w]&&X.c[v]==Y.c[w]){ bool ok=true; for(size_t j=0;j<i&&ok;j++) ok=A[v][ord[j]]==A[w][m[ord[j]]]; if(!ok) continue; m[v]=w; us[w]=1; rec(i+1); us[w]=0; m[v]=-1; } }; rec(0); }
map<string,long> stat; int force_; long nas,nd2;
void study(const R&T){ int nf=T.size(); auto au=isos(T,T); bool as=au.size()==1; set<pair<V,V>> pred; Cub F; if(as){ nas++; F=primal(T);} 
  set<P> bas; for(int A=0;A<nf;A++) for(size_t i=0;i<T[A].size();i++){ int B=T[A][i]; if(B<A) continue; int C=T[A][(i+1)%T[A].size()],D=T[A][(i+T[A].size()-1)%T[A].size()]; if(T[A].size()!=6||T[B].size()!=6||T[C].size()!=5||T[D].size()!=5) continue;
    R Te=flip(T,A,B,C,D); auto I=isos(Te,T); for(auto&sm:I){ auto&m=sm.second; int o=1; { V p=m; while(1){ bool id=true; for(int v=0;v<nf;v++) id&=p[v]==v; if(id)break; for(int v=0;v<nf;v++) p[v]=m[p[v]]; o++; } }
      vector<P> g; P x=pr(C,D); while(1){ x=pr(m[x.first],m[x.second]); g.push_back(x); if(x==pr(A,B)) break; if(g.size()>10000){puts("BOUCLE");exit(1);} if(find(T[x.first].begin(),T[x.first].end(),x.second)==T[x.first].end()){puts("PAS UNE ARETE");exit(1);} }
      set<P> G(g.begin(),g.end()); vector<char> s(nf,0); int comp=0; for(int r=0;r<nf;r++) if(!s[r]){ comp++; V q{r}; s[r]=1; for(size_t h=0;h<q.size();h++) for(int w:T[q[h]]) if(!s[w]&&!G.count(pr(q[h],w))){s[w]=1;q.push_back(w);} }
      // cordes par region : composantes de l'ensemble des triangles relies par g
      map<array<int,3>,array<int,3>> uf; function<array<int,3>(array<int,3>)> fd=[&](array<int,3> t){ if(!uf.count(t)) uf[t]=t; while(uf[t]!=t) t=uf[t]; return t;}; map<P,vector<array<int,3>>> et; for(int v=0;v<nf;v++) for(size_t k=0;k<T[v].size();k++){ array<int,3> t{v,T[v][k],T[v][(k+1)%T[v].size()]}; int a0=t[0],b0=t[1]; sort(t.begin(),t.end()); if(G.count(pr(a0,b0))) et[pr(a0,b0)].push_back(t);} for(auto&z:et){ auto a=fd(z.second[0]); for(auto&t:z.second){ auto b=fd(t); if(a!=b) uf[b]=a; } } map<array<int,3>,int> cc; for(auto&z:et) cc[fd(z.second[0])]++; int mx=0; for(auto&z:cc) mx=max(mx,z.second);
      string k=string(as?"ASYM":"sym ")+" orient "+(sm.first>0?"+":"-")+" ordre "+to_string(o)+" m'="+to_string(g.size())+(comp==1?" connexe":" NON-CONNEXE")+" cordes/region "+to_string(mx); if(!stat[k]++) { cout<<"n="<<2*nf-4<<" "<<k<<endl; }
      if(as&&force_){ // triangles -> atomes
        auto tid=[&](int a,int b,int c){ array<int,3> t{a,b,c}; sort(t.begin(),t.end()); return F.id.count(t)?F.id[t]:-1;}; int p=tid(A,B,C),q=tid(A,B,D); V phi(F.n,-1); for(int v=0;v<F.n;v++) if(v!=p&&v!=q) phi[v]=tid(m[F.tri[v][0]],m[F.tri[v][1]],m[F.tri[v][2]]); int p2=tid(m[A],m[C],m[D]),q2=tid(m[B],m[C],m[D]); // p' (A,C,D) et q' (B,C,D) dans F_e
        int a=-1,xx=-1,b=-1,y=-1; for(int w:F.a[p]) if(w!=q){ auto t=F.tri[w]; bool hA=count(t.begin(),t.end(),A); (hA?a:xx)=w;} for(int w:F.a[q]) if(w!=p){ auto t=F.tri[w]; bool hA=count(t.begin(),t.end(),A); (hA?y:b)=w;}
        // F_e : atome (A,C,D) voisin de a et y ; atome (B,C,D) voisin de x et b. Avec p:{x,b}, q:{y,a}
        phi[p]=q2; phi[q]=p2; for(V S:{V{p,q},V{a,b},V{xx,y}}){ V f=phi; if(S[0]==xx) swap(f[p],f[q]); /* pour {x,y} il faut echanger p et q dans F_e */ sort(S.begin(),S.end()); for(int s:S) f[s]=-1; pred.insert({S,f}); } }
    } }
  if(as&&force_){ int n=F.n; set<pair<V,V>> got; for(int k:{1,2}){ map<vector<U>,vector<Del>> H; if(k==1) for(int i=0;i<n;i++){Del d=wl(F,{i}); H[d.key].push_back(d);} else for(int i=0;i<n;i++) for(int j=i+1;j<n;j++){Del d=wl(F,{i,j}); H[d.key].push_back(d);} vector<pair<V,V>> out; for(auto&h:H) for(auto&X:h.second) for(auto&Y:h.second) bt(F,X,Y,out); if(k==1&&out.size()){puts("DEFICIENCE 1 !");exit(1);} got.insert(out.begin(),out.end()); }
    if(got!=pred){ printf("n=%d DESACCORD theoreme 2: force brute %zu, bascules %zu\n",n,got.size(),pred.size()); exit(1);} if(got.size()) nd2++; } }
int main(int c,char**v){ int lo=atoi(v[1]),hi=atoi(v[2]),ipr=atoi(v[3]); force_=atoi(v[4]); for(int n=lo;n<=hi;n+=2){ int nf=n/2+2; set<V> seen; nas=nd2=0; long nsp=0;
  vector<int> d(nf); function<void(int,int,St&)> rec=[&](int k,int p5,St&s){ if(p5>12||p5+(nf-k)<12) return; if(k==nf){ nsp++; R T; if(!embed(nf,s.E,T)) return; for(int i=0;i<nf;i++) if((int)T[i].size()!=d[i]) return; if(ipr) for(auto&r:T) if(r.size()==5) for(int w:r) if(T[w].size()==5) return; V cd=canon(T); if(seen.insert(cd).second) study(T); return; }
    for(int x:{5,6}){ d[k]=x; St t=s; if(k==0){ t.b.push_back({0,x}); } else if(k==1){ t.b[0].second--; t.b.push_back({1,x-1}); t.E.push_back({0,1}); } else { size_t e0=t.E.size(); if(!addf(t,k,x,k==nf-1)) continue; if(ipr&&x==5){ bool bad=false; for(size_t i=e0;i<t.E.size();i++) bad|=d[t.E[i].first]==5; if(bad) continue; } } if(ipr&&k==1&&x==5&&d[0]==5) continue; rec(k+1,p5+(x==5),t); } };
  St s; rec(0,0,s); printf("n=%d isomeres %zu sans symetrie %ld%s\n",n,seen.size(),nas,force_?(" dont profondeur 2 (theoreme 2 confirme) "+to_string(nd2)).c_str():""); fflush(stdout); }
 puts("--- bilan"); for(auto&x:stat) printf("%6ld  %s\n",x.second,x.first.c_str()); }
