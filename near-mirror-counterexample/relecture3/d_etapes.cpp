// Enumeration (spirale) des fullerenes a nv faces ; pour chaque F asymetrique et chaque F_e ~ F, controle des etapes de 6.1-6.5.
#include <bits/stdc++.h>
using namespace std; typedef vector<vector<int>> G; typedef vector<signed char> Code;
static int NV;
// remontage de spirale -> liste d'adjacence en rotation
bool wind(const vector<int>&deg,G&R){
  int n=deg.size(); vector<int> rest(deg); vector<array<int,3>> T; deque<int> bd; // bord (cyclique)
  auto con=[&](int){};(void)con;
  vector<vector<int>> dummy; map<pair<int,int>,int> nx;
  auto tri=[&](int a,int b,int c){ T.push_back({a,b,c}); };
  // bord : bd[0..], dernier ajoute a la fin
  // valence restante = nb d'aretes encore a placer
  if(n<4) return false;
  bd={0,1}; rest[0]--;rest[1]--;
  for(int v=2;v<n-1;v++){
    // v joint back() et front()
    int f=bd.front(),b=bd.back();
    tri(b,f,v); if(f==b) return false;
    rest[f]--;rest[b]--;rest[v]-=2;
    if(rest[f]<0||rest[b]<0||rest[v]<0) return false;
    bd.push_back(v);
    // fermer : tant que front (premier) sature -> v joint le suivant ; idem back precedent
    while(rest[bd.front()]==0){
      if(bd.size()<4) return false;
      int x=bd.front(); bd.pop_front(); int y=bd.front(); tri(v,x,y);
      rest[v]--;rest[y]--; if(rest[v]<0||rest[y]<0) return false; }
    while(rest[bd[bd.size()-2]]==0){
      if(bd.size()<4) return false;
      int x=bd[bd.size()-2]; bd.erase(bd.end()-2); int y=bd[bd.size()-2]; tri(y,x,v);
      rest[v]--;rest[y]--; if(rest[v]<0||rest[y]<0) return false; }
    if(rest[v]==0&&v<n-1) return false;
  }
  int v=n-1; if((int)bd.size()!=deg[v]) return false;
  for(int x:bd) if(rest[x]!=1) return false;
  for(size_t i=0;i<bd.size();i++) tri(bd[i],bd[(i+1)%bd.size()],v);
  if((int)T.size()!=2*n-4) return false;
  static thread_local vector<int> M; M.assign(n*n,-1);
  for(auto&t:T) for(int i=0;i<3;i++){int a=t[i],b=t[(i+1)%3],c=t[(i+2)%3]; if(M[a*n+b]>=0||a==b) return false; M[a*n+b]=c;}
  R.assign(n,{});
  for(int x=0;x<n;x++){int y0=-1;for(int y=0;y<n;y++)if(M[x*n+y]>=0){y0=y;break;} if(y0<0)return false; int y=y0;do{R[x].push_back(y);y=M[x*n+y];if(y<0||R[x].size()>6)return false;}while(y!=y0); if((int)R[x].size()!=deg[x])return false;}
  return true;}
void code(const G&R,int x,int k0,int sg,Code&c,vector<int>&Q){
  int n=R.size(); vector<int> num(n,-1),fi(n); c.clear();Q.clear(); num[x]=0;fi[x]=k0;Q.push_back(x);
  for(size_t i=0;i<Q.size();i++){int v=Q[i],d=R[v].size();c.push_back(d);for(int t=0;t<d;t++){int u=R[v][((fi[v]+sg*t)%d+d)%d]; if(num[u]<0){num[u]=Q.size();Q.push_back(u);fi[u]=find(R[u].begin(),R[u].end(),v)-R[u].begin();} c.push_back(num[u]);}}}
int canon(const G&R,Code&best,vector<int>&bq,int&bs){int cnt=0;best.clear();Code c;vector<int>Q;
  for(size_t x=0;x<R.size();x++)if(R[x].size()==5)for(int k=0;k<5;k++)for(int s:{1,-1}){code(R,x,k,s,c,Q);if(best.empty()||c<best){best=c;bq=Q;bs=s;cnt=1;}else if(c==best)cnt++;}return cnt;}
typedef pair<int,int> E; E mk(int a,int b){return a<b?E(a,b):E(b,a);}
map<string,long> stat; bool all3=false;
void etude(const G&R){ int n=R.size(); Code c0;vector<int>q0;int s0; if(canon(R,c0,q0,s0)!=1)return; stat["1 F asymetriques"]++;
  bool ipr=true; for(int x=0;x<n;x++)if(R[x].size()==5)for(int y:R[x])if(R[y].size()==5)ipr=false;
  for(int A=0;A<n;A++)if(R[A].size()==6)for(int i=0;i<6;i++){int B=R[A][i];if(B<A||R[B].size()!=6)continue;int C=R[A][(i+1)%6],D=R[A][(i+5)%6]; if(R[C].size()!=5||R[D].size()!=5)continue; if(find(R[C].begin(),R[C].end(),D)!=R[C].end())continue;
    G S=R; S[A].erase(S[A].begin()+i); S[B].erase(find(S[B].begin(),S[B].end(),A));
    auto ins=[&](int X,int Y,int P,int Q){ // inserer Y dans X entre P et Q (consecutifs)
      int d=S[X].size();for(int t=0;t<d;t++){int a=S[X][t],b=S[X][(t+1)%d];if((a==P&&b==Q)||(a==Q&&b==P)){S[X].insert(S[X].begin()+t+1,Y);return;}}abort();};
    ins(C,D,A,B);ins(D,C,A,B);
    Code c1;vector<int>q1;int s1;canon(S,c1,q1,s1); if(c1!=c0)continue;
    vector<int> psi(n); for(int t=0;t<n;t++)psi[q1[t]]=q0[t]; bool renv=s0!=s1;
    // suite g_k
    vector<E> g{mk(C,D)}; while(g.back()!=mk(A,B)&&g.size()<2000){auto p=g.back();g.push_back(mk(psi[p.first],psi[p.second]));}
    int M=g.size()-1; if(set<E>(g.begin(),g.end()).size()!=g.size())stat["ERREUR (1)"]++;
    set<E> cut(g.begin()+1,g.end()); vector<set<int>> Tp(n); for(int x=0;x<n;x++)for(int y:R[x])if(!cut.count(mk(x,y)))Tp[x].insert(y);
    for(int x=0;x<n;x++)for(int y:Tp[x])if(!Tp[psi[x]].count(psi[y]))stat["ERREUR T' non conserve"]++;
    vector<int> co(n,-1);int nc=0;for(int x=0;x<n;x++)if(co[x]<0){vector<int>q{x};co[x]=nc;while(q.size()){int v=q.back();q.pop_back();for(int y:Tp[v])if(co[y]<0)co[y]=nc,q.push_back(y);}nc++;}
    // ordre sur les faces et sur les atomes
    auto ord=[](vector<int>p){long o=1;vector<char>v(p.size());for(size_t i=0;i<p.size();i++)if(!v[i]){long l=0;for(int j=i;!v[j];j=p[j])v[j]=1,l++;o=o/__gcd(o,l)*l;}return o;};
    long of=ord(psi);
    // atomes : p=ACD<->ABC , q=BCD<->ABD
    map<array<int,3>,int> id; auto key=[](int a,int b,int c){array<int,3>t{a,b,c};sort(t.begin(),t.end());return t;};
    for(int x=0;x<n;x++)for(size_t t=0;t<R[x].size();t++){auto k=key(x,R[x][t],R[x][(t+1)%R[x].size()]);if(!id.count(k)){int z=id.size();id[k]=z;}}
    vector<int> at(id.size()),at2; for(auto&kv:id){auto k=kv.first; if(k==key(A,B,C))k=key(A,C,D);else if(k==key(A,B,D))k=key(B,C,D); at[kv.second]=id.at(key(psi[k[0]],psi[k[1]],psi[k[2]]));}
    at2=at;swap(at2[id[key(A,B,C)]],at2[id[key(A,B,D)]]);
    long o1=ord(at),o2=ord(at2);
    char b[200];snprintf(b,200,"2 F_e~F ipr=%d T' morceaux=%d M=%d renverse=%d ordre faces=%ld atomes=%ld/%ld",ipr,nc,M,renv,of,o1,o2);stat[b]++;
  }}
int main(int ac,char**av){ if(ac>2){ifstream f(av[2]);int n;f>>n;G R(n);for(auto&L:R){int d;f>>d;L.resize(d);for(int&y:L)f>>y;}etude(R);printf("%s\n",av[2]);for(auto&k:stat)printf("   %s : %ld\n",k.first.c_str(),k.second);return 0;}
int nv=atoi(av[1]);NV=nv; set<Code> seen; vector<int> P(12); 
  // enumeration des positions de 12 pentagones, avec elagage par remontage complet seulement (petites tailles)
  vector<int> idx(12);iota(idx.begin(),idx.end(),0); vector<int>deg(nv);G R;long tot=0;
  while(true){fill(deg.begin(),deg.end(),6);for(int i:idx)deg[i]=5; if(wind(deg,R)){Code c;vector<int>q;int s;canon(R,c,q,s);if(seen.insert(c).second){tot++;etude(R);}}
    int i=11;while(i>=0&&idx[i]==nv-12+i)i--; if(i<0)break; idx[i]++;for(int j=i+1;j<12;j++)idx[j]=idx[j-1]+1; }
  printf("C%d : %ld fullerenes\n",2*nv-4,tot);for(auto&k:stat)printf("   %s : %ld\n",k.first.c_str(),k.second);}
