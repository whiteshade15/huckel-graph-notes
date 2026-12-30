// Enumeration directe (Redelmeier) des ensembles connexes de N triangles de perimetre minimal, puis
// action geometrique des 12 isometries (aucun mot, aucun theoreme de la note).
// usage: enum_iso N elague   elague=0: aucune coupe ; 1: coupes elementaires et rigoureuses :
//   (i) perimetre du plus petit hexagone contenant X <= P(X) (projections) ; (ii) aire hexagone <= h^2/6,
//   donc au plus p^2/6-N cellules de cet hexagone peuvent etre rejetees.
// sortie: N p c orbites | fixes id r60 r120 r180 r240 r300 | 6 reflexions
#include <bits/stdc++.h>
using namespace std; typedef long long ll;
const int S=96; static int NB[S*S*2][3]; static bool occ[S*S*2]; static unsigned char st[S*S*2];
int N,P,root,prune_,D; ll bad=0; vector<int> cur,rej; vector<vector<int>> found;
int id(int x,int y,int o){return (y*S+x)*2+o;}
struct B{int x0,x1,y0,y1,s0,s1;};
B ext(B b,int c){int o=c&1,x=(c>>1)%S,y=(c>>1)/S; b.x0=min(b.x0,x);b.x1=max(b.x1,x+1);b.y0=min(b.y0,y);b.y1=max(b.y1,y+1);
  b.s0=min(b.s0,x+y+o);b.s1=max(b.s1,x+y+1+o);return b;}
bool in(const B&b,int c){B d=ext(b,c);return !memcmp(&b,&d,sizeof b);}
void rec(vector<int>&U,size_t f,int n,int p,B b){ size_t r0=rej.size();
 for(size_t i=f;i<U.size();i++){int c=U[i],e=0;for(int k=0;k<3;k++)e+=occ[NB[c][k]];int p2=p+3-2*e;B b2=ext(b,c);
  bool ok=true; if(prune_){ if(b2.x1-b2.x0+b2.y1-b2.y0+b2.s1-b2.s0>P)ok=false; else {int t=0;for(int r:rej)if(in(b2,r)&&++t>D){ok=false;break;}}}
  if(ok){ if(n+1==N){ if(p2<P)bad++; if(p2==P){cur.push_back(c);found.push_back(cur);cur.pop_back();}}
   else{occ[c]=1;cur.push_back(c);size_t s=U.size();for(int k=0;k<3;k++){int d=NB[c][k];if(d>root&&!st[d]){st[d]=1;U.push_back(d);}}
    rec(U,i+1,n+1,p2,b2);while(U.size()>s){st[U.back()]=0;U.pop_back();}cur.pop_back();occ[c]=0;}}
  if(prune_){rej.push_back(c); int t=0; if(n){for(int r:rej)if(in(b,r))t++; if(t>D)break;}}
 } rej.resize(r0);}
typedef vector<pair<int,int>> Sh;
Sh norm(Sh s){int a=1e9,b=1e9;for(auto&q:s){a=min(a,q.first);b=min(b,q.second);} a=(a+3000)/3*3-3000;b=(b+3000)/3*3-3000;for(auto&q:s){q.first-=a;q.second-=b;}sort(s.begin(),s.end());return s;}
int main(int ac,char**v){N=atoi(v[1]);prune_=atoi(v[2]);
 P=0;while((ll)P*P<6LL*N||((P-N)&1))P++; D=P*P/6-N;
 for(int y=1;y<S-1;y++)for(int x=1;x<S-1;x++){int*r=NB[id(x,y,0)];r[0]=id(x,y,1);r[1]=id(x-1,y,1);r[2]=id(x,y-1,1);r=NB[id(x,y,1)];r[0]=id(x,y,0);r[1]=id(x+1,y,0);r[2]=id(x,y+1,0);}
 for(int o=0;o<2;o++){root=id(S/2,2,o);vector<int>U{root};st[root]=1;rec(U,0,0,0,B{999,-999,999,-999,999,-999});st[root]=0;}
 set<Sh> all; ll fix[12]={0}; vector<Sh> L;
 for(auto&f:found){Sh s;for(int c:f){int o=c&1,x=(c>>1)%S,y=(c>>1)/S;s.push_back({3*x+1+o,3*y+1+o});}s=norm(s);L.push_back(s);all.insert(s);}
 if(all.size()!=L.size()){puts("DOUBLON");return 1;}
 set<Sh> reps; for(auto&s:L){Sh best=s;Sh g=s;for(int k=0;k<12;k++){Sh h=norm(g);if(h==s)fix[k]++;if(!all.count(h)){puts("NON STABLE");return 1;}best=min(best,h);
   for(auto&q:g){int x=q.first,y=q.second;q={-y,x+y};} if(k==5)for(auto&q:g)swap(q.first,q.second);} reps.insert(best);}
 printf("%d %d %zu %zu |",N,P,L.size(),reps.size());for(int k=0;k<12;k++)printf(" %lld%s",fix[k],k==5?" |":"");printf(" sous_min=%lld\n",bad);}
