// B&B : voisinages d'une arete du reseau hexagonal. moments entiers bornes par [L,U]
#include <bits/stdc++.h>
using namespace std; typedef long long ll; typedef array<int,2> H; typedef __int128 LL;
int K; bool LOW; 
vector<H> hexs; map<H,int> hid; vector<vector<array<int,3>>> adj; // voisin, hex1, hex2 (-1: hors zone)
map<array<int,3>,int> vid; vector<array<int,3>> vs; // sommet = (type,a,b) ; up: p,(p+10),(p+01); down: p+10,p+01,p+11
int nv,u,v,nh; vector<double> dummy;
struct Pol{vector<double> c;}; vector<Pol> pool; vector<ll> hits;
array<H,3> tri(array<int,3> t){int a=t[1],b=t[2]; if(!t[0])return {H{a,b},H{a+1,b},H{a,b+1}}; return {H{a+1,b},H{a,b+1},H{a+1,b+1}};}
vector<char> st; // 0 inconnu,1 present,2 absent
ll nodes=0,maxn; FILE*fo; int emitted=0,maxe; mt19937 rng(1);
void moms(bool up,vector<double>&m){
  static vector<double> X[2][12]; int R=K/2+1;
  for(int s=0;s<2;s++){X[s][0].assign(nv,0);X[s][0][s?v:u]=1;
    for(int i=1;i<=R;i++){auto&Y=X[s][i];auto&Z=X[s][i-1];Y.assign(nv,0);
      for(int x=0;x<nv;x++)if(Z[x]!=0)for(auto&e:adj[x]){bool on=false;for(int q=1;q<3;q++){int h=e[q];int c=h<0?0:st[h];if(c==1||(c==0&&up))on=true;}
        if(on)Y[e[0]]+=Z[x];}}}
  m.assign(K+1,0);
  for(int k=0;k<=K;k++){int i=k/2,j=k-i;double r=0;
    if(k%2==0){for(int s=0;s<2;s++)for(int x=0;x<nv;x++)r+=X[s][i][x]*X[s][j][x];r/=2;}
    else for(int x=0;x<nv;x++)r+=X[0][i][x]*X[1][j][x];
    m[k]=r;}
}
vector<double> L,U; 
bool pruned(){ // polynome: borne inf garantie >= 0 (constante deja decalee de la cible)
  moms(false,L);moms(true,U);
  for(size_t p=0;p<pool.size();p++){double s=0;auto&c=pool[p].c;for(int k=0;k<=K;k++)s+=c[k]*(c[k]>0?L[k]:U[k]);
    if(s>=1e-7){hits[p]++;if(p&&hits[p]>hits[p-1]){swap(pool[p],pool[p-1]);swap(hits[p],hits[p-1]);}return true;}}
  return false;}
double pe;
void rec(int d){ if(emitted>=maxe)return; nodes++;
  if(d>=2&&st[0]==2&&st[1]==2)return;
  if(d>=1&&pruned())return;
  bool leaf=d==nh;
  if(leaf||(d>=2&&rng()%1000000<pe*1e6)){fprintf(fo,"%d %d",leaf,d);for(int k=0;k<=K;k++)fprintf(fo," %.0f %.0f",2*L[k],2*U[k]);fprintf(fo," ");for(int i=0;i<d;i++)fputc('0'+st[i],fo);fputc('\n',fo);emitted++;}
  if(leaf)return;
  int o=rng()%2+1;for(int t=0;t<2;t++){st[d]=t?3-o:o;rec(d+1);}st[d]=0;}
int main(int c,char**a){K=atoi(a[1]);maxe=atoi(a[3]);pe=atof(a[4]);rng.seed(atoi(a[5]));
  // arete uv entre hex (0,0) et (1,0) : sommets up(0,0) et down(0,-1)
  array<int,3> su{0,0,0},sv{1,0,-1};vid[su]=0;vid[sv]=1;vs={su,sv};u=0;v=1;vector<int> D={0,0};
  int R=(K+1)/2;
  auto nb=[&](array<int,3>t){int A=t[1],B=t[2];vector<array<int,3>>r;if(!t[0])r={{1,A,B},{1,A,B-1},{1,A-1,B}};else r={{0,A,B},{0,A,B+1},{0,A+1,B}};return r;};
  for(size_t i=0;i<vs.size();i++)if(D[i]<R)for(auto w:nb(vs[i]))if(!vid.count(w)){vid[w]=vs.size();vs.push_back(w);D.push_back(D[i]+1);}
  nv=vs.size();adj.resize(nv);
  vector<tuple<int,int,int,H>> cand; map<H,int> best;
  struct E{int x,y;H h1,h2;};vector<E> es;
  for(int i=0;i<nv;i++)for(auto w:nb(vs[i]))if(vid.count(w)){int j=vid[w];if(D[i]+1+D[j]>K && true)continue;
      auto p=tri(vs[i]),q=tri(w);vector<H> cm;for(auto&x:p)for(auto&y:q)if(x==y)cm.push_back(x);
      es.push_back({i,j,cm[0],cm[1]});int dd=D[i]+D[j];for(auto&h:cm)if(!best.count(h)||best[h]>dd)best[h]=dd;}
  vector<pair<pair<int,double>,H>> o;for(auto&b:best){double x=b.first[0]+.5*b.first[1]-.5,y=b.first[1]*.866;o.push_back({{b.second,x*x+y*y},b.first});}
  sort(o.begin(),o.end());for(auto&x:o){hid[x.second]=hexs.size();hexs.push_back(x.second);}nh=hexs.size();
  for(auto&e:es)adj[e.x].push_back({e.y,hid[e.h1],hid[e.h2]});
  st.assign(nh,0);
  ifstream f(a[2]);string s;while(getline(f,s)){istringstream is(s);Pol p;double z;while(is>>z)p.c.push_back(z);if((int)p.c.size()<K+1)p.c.resize(K+1,0);pool.push_back(p);}hits.assign(pool.size(),0);
  fo=stdout;fprintf(stderr,"nv %d nh %d premiers hex (%d,%d) (%d,%d) pool %zu\n",nv,nh,hexs[0][0],hexs[0][1],hexs[1][0],hexs[1][1],pool.size());
  if(maxe==-1){string z;ll n=0,un=0;while(cin>>z){n++;int d=z.size();if(z=="-")d=0;for(int i=0;i<nh;i++)st[i]=i<d?z[i]-'0':0;
    if(d>=2&&st[0]==2&&st[1]==2)continue; if(pruned())continue;un++;printf("%d %d",d==nh,d);for(int k=0;k<=K;k++)printf(" %.0f %.0f",2*L[k],2*U[k]);printf(" %s\n",z.c_str());}
    if(c>6){FILE*g=fopen(a[6],"w");for(size_t p=0;p<pool.size();p++){fprintf(g,"%lld ",hits[p]);for(double z:pool[p].c)fprintf(g,"%.17g ",z);fprintf(g,"\n");}fclose(g);}
    return 0;}
  rec(0);fprintf(stderr,"noeuds %lld emis %d %s\n",nodes,emitted,emitted>=maxe?"PARTIEL":"COMPLET");
  if(c>6){FILE*g=fopen(a[6],"w");for(size_t p=0;p<pool.size();p++)if(hits[p]){for(double z:pool[p].c)fprintf(g,"%.17g ",z);fprintf(g,"\n");}fclose(g);}
}
