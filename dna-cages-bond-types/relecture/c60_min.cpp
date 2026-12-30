// Minoration C60, serveur pilote par c60_min.py.  usage: c60_min ENS K   (K=37 ou 38)
// Etiquetage en etoiles a <=K classes : centres = recouvrement, I = complement independant, |I|>=60-K ; |I|=60-K+s => au plus s coupures de centre.
// Une coupure (c,e) : l'arete c-e est mise a part des autres aretes de centre c (toute partition d'une etoile de <=3 aretes en 2 parts est de ce type).
// Coupe : r entier >=0, 1<=somme<=59, equilibre exactement => liste d'arcs centre->bout de poids r_w-r_c non nul. Une etiquette qui garde ces groupes realise r.
// Valable donc pour tout etiquetage ou chaque arc de la coupe est affecte a ce centre et n'est pas coupe. 120 images par automorphisme.
#include <bits/stdc++.h>
using namespace std; typedef unsigned long long U; typedef vector<int> V; int n=60; V adj[60]; vector<V> A; mt19937 rng(7);
struct Cut{ U src; vector<short> arcs; }; vector<Cut> P; set<vector<short>> seen; // arc = 3*c+indice dans adj[c]
int ai(int c,int w){for(int i=0;i<3;i++)if(adj[c][i]==w)return 3*c+i;abort();}
struct Cl{unsigned p,q;}; // litteraux : bit var=1 si l'arete va au plus petit sommet
bool dpll(vector<Cl>&c,unsigned T,unsigned F,unsigned&out){ for(;;){ bool ch=false; int bs=99;unsigned bl=0;bool bp=false; for(auto&x:c){ if((x.p&T)||(x.q&F))continue; unsigned a=x.p&~F,b=x.q&~T; int k=__builtin_popcount(a)+__builtin_popcount(b); if(k==0)return false; if(k==1){if(a)T|=a;else F|=b;ch=true;} else if(k<bs){bs=k; if(a){bl=a&-a;bp=true;}else{bl=b&-b;bp=false;}} }
    if(ch)continue; if(bs==99){out=T|(rng()&~F);return true;} 
    if(bp){ if(dpll(c,T|bl,F,out))return true; F|=bl;} else { if(dpll(c,T,F|bl,out))return true; T|=bl;} } }
int main(int ac,char**av){ int K=atoi(av[2]); vector<pair<int,U>> S; {ifstream f(av[1]);string k;while(f>>k){if(k=="E"){int a,b;f>>a>>b;adj[a].push_back(b);adj[b].push_back(a);}else{int z;U u;f>>z>>u;if(z>=60-K)S.push_back({z,u});}}}
  for(auto&s:S){U u=s.second;assert(__builtin_popcountll(u)==s.first);for(int v=0;v<60;v++)if(u>>v&1)for(int w:adj[v])assert(!(u>>w&1));}
  { V f(60,-1),ord{0},par{-1}; U s=1; for(size_t i=0;i<ord.size();i++)for(int w:adj[ord[i]])if(!(s>>w&1)){s|=1ULL<<w;ord.push_back(w);par.push_back(ord[i]);}
    function<void(int,U)> rec=[&](int i,U used){ if(i==60){A.push_back(f);return;} int x=ord[i];V cd;if(par[i]<0){cd.resize(60);iota(cd.begin(),cd.end(),0);}else cd=adj[f[par[i]]]; for(int y:cd)if(!(used>>y&1)){bool k=true;for(int w:adj[x])if(f[w]>=0&&count(adj[y].begin(),adj[y].end(),f[w])==0){k=false;break;} if(k){f[x]=y;rec(i+1,used|1ULL<<y);f[x]=-1;}} }; rec(0,0); assert(A.size()==120);}
  shuffle(S.begin(),S.end(),rng); long cases=0; size_t i=0; string cmd; bool final=false; int KEEP=30; auto t0=chrono::steady_clock::now();
  while(cin>>cmd){ if(cmd=="R"){ // 90 affectations "a b centre part" puis 60 r
      vector<array<int,4>> as(90); for(auto&x:as)cin>>x[0]>>x[1]>>x[2]>>x[3]; vector<int> r(60);long tot=0;for(int&x:r){cin>>x;if(x<0)abort();tot+=x;} if(tot<1||tot>59)abort();
      map<pair<int,int>,int> bal; vector<short> arcs; set<pair<int,int>> es; for(auto&x:as){ if(!count(adj[x[0]].begin(),adj[x[0]].end(),x[1])||!es.insert({min(x[0],x[1]),max(x[0],x[1])}).second)abort(); int c=x[2],w=c==x[0]?x[1]:x[0]; if(c!=x[0]&&c!=x[1])abort(); bal[{c,x[3]}]+=r[w]-r[c]; if(r[w]!=r[c])arcs.push_back(ai(c,w)); } for(auto&b:bal)if(b.second)abort();
      int added=0; for(auto&f:A){ vector<short> q; U s=0; for(int a:arcs){int c=f[a/3];q.push_back(ai(c,f[adj[a/3][a%3]]));s|=1ULL<<c;} sort(q.begin(),q.end()); if(seen.insert(q).second){P.push_back({s,q});added++;} } if(arcs.empty())abort(); }
    else if(cmd=="N"||cmd=="F"){ // continuer / passe finale complete
      if(cmd=="F"){i=0;cases=0;final=true;} int out=0; int lim=KEEP; 
      for(;i<S.size()&&out<lim;){ U I=S[i].second; int sp=S[i].first-(60-K); vector<vector<pair<int,int>>> E; map<int,pair<int,int>> var; int nv=0; // arc->(var,signe)
        for(int a=0;a<60;a++)if(!(I>>a&1))for(int k=0;k<3;k++){int b=adj[a][k];if(a<b&&!(I>>b&1)){var[3*a+k]={nv,1};var[ai(b,a)]={nv,0};nv++;}} assert(nv<=30);
        int vv[180],sg[180];fill(vv,vv+180,-1);for(auto&x:var){vv[x.first]=x.second.first;sg[x.first]=x.second.second;}
        vector<Cl> C; vector<const Cut*> who; for(auto&p:P)if(!(p.src&I)){ Cl c{0,0}; for(int a:p.arcs)if(vv[a]>=0){ if(sg[a])c.q|=1u<<vv[a];else c.p|=1u<<vv[a]; } if(c.p&c.q)continue; C.push_back(c);who.push_back(&p);}
        vector<int> arcs; for(int c=0;c<60;c++)if(!(I>>c&1))for(int k=0;k<3;k++)arcs.push_back(3*c+k);
        vector<bitset<180>> bs(who.size()); if(sp)for(size_t j=0;j<who.size();j++)for(int a:who[j]->arcs)bs[j][a]=1;
        auto test=[&](V ban){ cases++; vector<Cl> D; for(size_t j=0;j<C.size();j++){bool sat=false;for(int b:ban)if(bs[j][b]){sat=true;break;} if(!sat){ if(!(C[j].p|C[j].q))return true; D.push_back(C[j]);}} sort(D.begin(),D.end(),[](const Cl&a,const Cl&b){return __builtin_popcount(a.p)+__builtin_popcount(a.q)<__builtin_popcount(b.p)+__builtin_popcount(b.q);});
          unsigned o; if(!dpll(D,0,0,o))return true; if(final)abort(); printf("S"); for(int a=0;a<60;a++)for(int k=0;k<3;k++){int b=adj[a][k];if(a<b){int c=I>>a&1?b:I>>b&1?a:(o>>vv[3*a+k]&1)?a:b; int w=a+b-c; int part=0; for(size_t z=0;z<ban.size();z++)if(ban[z]==ai(c,w))part=z+1; printf(" %d %d %d %d",a,b,c,part);}} puts(""); out++; return false; };
        // d'abord sans clause coupee : si une clause vide independante des coupures existe pour toute coupure, rien a faire de plus
        bool ok=true; if(sp==0)ok=test({}); else if(sp==1){ for(int a:arcs){ if(!test({a})){ok=false; if(out>=lim)break;} } } else { for(size_t x=0;x<arcs.size();x++){for(size_t y=0;y<x;y++)if(!test({arcs[x],arcs[y]})){ok=false;if(out>=lim)break;} if(out>=lim)break;} }
        if(ok)i++; else break; }
      printf("D %zu %zu %zu %ld %.0f\n",i,S.size(),P.size(),cases,chrono::duration<double>(chrono::steady_clock::now()-t0).count()); fflush(stdout); } } }
