// Pour n pair: existe-t-il un anneau auto-evitant a n sommets atteignant la borne ?
// Triangles (x,y,t): t=0 "haut" sommets (x,y),(x+1,y),(x,y+1); t=1 "bas" (x+1,y),(x,y+1),(x+1,y+1)
#include <bits/stdc++.h>
using namespace std; typedef vector<int> VI;
int pmin(int m){ if(m==0)return 0; int s=0; while((long)s*s<6L*m || ((s^m)&1)) s++; return s;}
struct G{ vector<array<int,3>> nb; int n;};
const int W=64;
inline int id(int x,int y,int t){return ((y*W+x)<<1)|t;}
static int idx[W*W*2+8];
void build(const VI&c,G&g){ g.n=c.size(); g.nb.assign(g.n,{-1,-1,-1}); for(int i=0;i<g.n;i++)idx[c[i]]=i+1;
 for(int i=0;i<g.n;i++){int t=c[i]&1,x=(c[i]>>1)%W,y=(c[i]>>1)/W;int q[3]; if(!t){q[0]=id(x,y,1);q[1]=id(x-1,y,1);q[2]=id(x,y-1,1);}else{q[0]=id(x,y,0);q[1]=id(x+1,y,0);q[2]=id(x,y+1,0);}
  int k=0; for(int j=0;j<3;j++) if(idx[q[j]]) g.nb[i][k++]=idx[q[j]]-1; }
 for(int v:c)idx[v]=0;}
// cycle hamiltonien, propagation + retour arriere
struct H{ const G&g; int n; vector<array<signed char,3>> st; VI on,off,en; vector<array<int,3>> tr; int used; long nodes=0; int m;
 vector<pair<int,int>> hist; // (type,...)
 H(const G&g):g(g),n(g.n){}
 struct S{ vector<array<signed char,3>> st; VI on,av,en; int used;};
 bool setOn(S&s,int u,int k,VI&q){ int v=g.nb[u][k]; int kk=0; while(g.nb[v][kk]!=u)kk++; if(s.st[u][k]==1)return true; if(s.st[u][k]==-1)return false;
  if(s.on[u]==2||s.on[v]==2)return false; int a=s.en[u],b=s.en[v]; if(a==v && s.used!=m-1) return false; 
  s.st[u][k]=s.st[v][kk]=1; s.on[u]++;s.on[v]++;s.used++; s.en[a]=b;s.en[b]=a; q.push_back(u);q.push_back(v); 
  // extremites a et b adjacentes: arete interdite
  if(s.used!=m-1){ for(int j=0;j<3;j++) if(g.nb[a][j]==b && s.st[a][j]==0) if(!setOff(s,a,j,q))return false; }
  return true;}
 bool setOff(S&s,int u,int k,VI&q){ if(s.st[u][k]==-1)return true; if(s.st[u][k]==1)return false; int v=g.nb[u][k]; int kk=0; while(g.nb[v][kk]!=u)kk++; s.st[u][k]=s.st[v][kk]=-1; s.av[u]--;s.av[v]--; if(s.av[u]<2||s.av[v]<2)return false; q.push_back(u);q.push_back(v);return true;}
 bool prop(S&s,VI&q){ while(!q.empty()){int u=q.back();q.pop_back(); if(s.on[u]==2){for(int k=0;k<3;k++)if(g.nb[u][k]>=0&&s.st[u][k]==0) if(!setOff(s,u,k,q))return false;} else if(s.av[u]==2){for(int k=0;k<3;k++)if(g.nb[u][k]>=0&&s.st[u][k]==0) if(!setOn(s,u,k,q))return false;}} return true;}
 S sol;
 bool rec(S s,VI q){ nodes++; if(!prop(s,q))return false; if(s.used==m){sol=s;return true;} int b=-1; for(int u=0;u<n;u++)if(s.on[u]==1){b=u;break;} if(b<0)for(int u=0;u<n;u++)if(s.on[u]<2&&s.av[u]>0){b=u;break;} if(b<0)return false;
  for(int k=0;k<3;k++)if(g.nb[b][k]>=0&&s.st[b][k]==0){S t=s;VI q2; if(setOn(t,b,k,q2)&&rec(t,q2))return true; q2.clear(); S r=s; if(!setOff(r,b,k,q2))return false; return rec(r,q2);} return false;}
 bool run(){ m=n; S s; s.st.assign(n,{0,0,0}); s.on.assign(n,0); s.av.assign(n,0); s.en.resize(n); iota(s.en.begin(),s.en.end(),0); s.used=0; VI q; for(int u=0;u<n;u++){for(int k=0;k<3;k++)if(g.nb[u][k]>=0)s.av[u]++; if(s.av[u]<2)return false; q.push_back(u);} return rec(s,q);}
};
vector<vector<VI>> parts; // partitions par taille
void genp(int n,int mx,VI&c,vector<VI>&o){ if(!n){o.push_back(c);return;} for(int k=min(n,mx);k>=1;k--){c.push_back(k);genp(n-k,k,c,o);c.pop_back();}}
// sommets de l'hexagone et directions
int dx[6]={1,0,-1,-1,0,1},dy[6]={0,1,1,0,-1,-1};
long shapes,okshapes; bool stopFirst;
// enumere les polyiamants (sans trou) d'aire m et perimetre p ; f(cells)
void enumShapes(int m,int p,function<bool(const VI&)> f){
 set<VI> seen;
 for(int a=0;a<=p;a++)for(int b=0;a+b<=p;b++)for(int c=0;a+b+c<=p;c++){ // a4+a5=a1+a2 ; a5+a6=a2+a3
  for(int e=0;e<=min(a+b,b+c);e++){int d=a+b-e,ff=b+c-e; if(a+b+c+d+e+ff!=p)continue; int A=(a+b+c)*(a+b+c)-a*a-c*c-e*e; 
   if(A<m||((A-m)&1))continue; int r=(A-m)/2; int s[6]={a,b,c,d,e,ff};
   // symetrie: garder rotation minimale
   {bool mn=true; for(int k=1;k<6&&mn;k++){VI u(6),v(6);for(int i=0;i<6;i++){u[i]=s[i];v[i]=s[(i+k)%6];} if(v<u)mn=false;} for(int k=0;k<6&&mn;k++){VI u(6),v(6);for(int i=0;i<6;i++){u[i]=s[i];v[i]=s[(k-i+12)%6];} if(v<u)mn=false;} if(!mn)continue;}
   int vx[6],vy[6]; int x=2,y=2; // decalage
   int mnx=0,mny=0; {int X=0,Y=0;for(int i=0;i<6;i++){X+=dx[i]*s[i];Y+=dy[i]*s[i];mnx=min(mnx,X);mny=min(mny,Y);}} x=2-mnx;y=2-mny; for(int i=0;i<6;i++){vx[i]=x;vy[i]=y;x+=dx[i]*s[i];y+=dy[i]*s[i];} // coin i : debut du cote i, fin du cote i-1
   int x0=1e9,x1=-1e9,y0=1e9,y1=-1e9,s0=1e9,s1=-1e9; for(int i=0;i<6;i++){x0=min(x0,vx[i]);x1=max(x1,vx[i]);y0=min(y0,vy[i]);y1=max(y1,vy[i]);s0=min(s0,vx[i]+vy[i]);s1=max(s1,vx[i]+vy[i]);}
   VI base; for(int Y=y0;Y<y1;Y++)for(int X=x0;X<x1;X++){ if(X+Y>=s0&&X+Y+1<=s1)base.push_back(id(X,Y,0)); if(X+Y+1>=s0&&X+Y+2<=s1)base.push_back(id(X,Y,1)); }
   if((int)base.size()!=A){fprintf(stderr,"aire %d %d\n",A,(int)base.size());exit(1);}
   static vector<char> in; in.assign(W*W*2,0); for(int t:base)in[t]=1;
   VI removed; bool stop=false; int useA[6]={0},useB[6]={0};
   auto cellAt=[&](double cx,double cy){ // centre -> cellule
     int X=floor(cx),Y=floor(cy); double fx=cx-X,fy=cy-Y; return id(X,Y,fx+fy>1?1:0);};
   function<void(int,int)> go=[&](int i,int left){ if(stop)return; if(i==6){ if(left)return; VI c; for(int t:base)if(in[t])c.push_back(t); if((int)c.size()!=m)return; for(int k=0;k<6;k++)if(useA[k]+useB[k]>s[k])return;
       // simple connexite: composantes et perimetre
       G g;build(c,g); int e2=0;for(auto&q:g.nb)for(int k=0;k<3;k++)e2+=q[k]>=0; if(3*m-e2!=p)return; VI vis(m,0),st{0};vis[0]=1;int cnt=1;while(!st.empty()){int u=st.back();st.pop_back();for(int k=0;k<3;k++){int v=g.nb[u][k];if(v>=0&&!vis[v]){vis[v]=1;cnt++;st.push_back(v);}}} if(cnt!=m)return;
       if(!seen.insert(c).second)return; shapes++; if(f(c))stop=true; return;}
     for(int k=0;k<=left;k++){ if(k&&(s[i]==0||s[(i+5)%6]==0))break; for(auto&l:parts[k]){ if(k&&((int)l.size()>s[i]||l[0]>s[(i+5)%6]))continue;
        // rhombes : position j le long du cote i, h le long du cote i-1 (en arriere)
        VI rm; bool ok=true; int d1=i,d2=(i+2)%6; // direction arriere du cote i-1 = i-1+3 = i+2
        for(int j=0;j<(int)l.size()&&ok;j++)for(int h=0;h<l[j]&&ok;h++){ double px=vx[i]+j*dx[d1]+h*dx[d2],py=vy[i]+j*dy[d1]+h*dy[d2]; int dm=(i+1)%6; 
          double c1x=px+(dx[d1]+dx[dm])/3.0,c1y=py+(dy[d1]+dy[dm])/3.0,c2x=px+(dx[d2]+dx[dm])/3.0,c2y=py+(dy[d2]+dy[dm])/3.0; for(int z:{cellAt(c1x,c1y),cellAt(c2x,c2y)}){ if(!in[z]){ok=false;break;} in[z]=0;rm.push_back(z);} }
        if(ok){useA[i]=l.size();useB[(i+5)%6]=k?l[0]:0; go(i+1,left-k); useA[i]=0;useB[(i+5)%6]=0;}
        for(int z:rm)in[z]=1; if(stop)return; } } };
   go(0,r); if(stop)return; } } }
int main(int c,char**v){int n0=atoi(v[1]),n1=atoi(v[2]);int ex=atoi(v[3]);bool all=false;int md=c>4?atoi(v[4]):0; for(int k=0;k<40;k++){vector<VI>o;VI q;genp(k,k,q,o);parts.push_back(o);}
 for(int n=n0;n<=n1;n+=2){ if(n%2)n++; shapes=0; long good=0; long maxnodes=0; VI wit; int m=n%4==2?n:n+1,p=pmin(m)+ex; if(md==2&&n%4==0)continue; if(md==4&&n%4==2)continue;
  enumShapes(m,p,[&](const VI&cells){ if(n%4==2){G g;build(cells,g);H h(g);bool r=h.run();maxnodes=max(maxnodes,h.nodes);if(r){good++;if(wit.empty())wit=cells;return !all;}return false;}
   G g0;build(cells,g0); for(int i=0;i<m;i++)if(g0.nb[i][2]>=0){VI cc=cells;cc.erase(cc.begin()+i);G g;build(cc,g);H h(g);bool r=h.run();maxnodes=max(maxnodes,h.nodes);if(r){good++;if(wit.empty())wit=cc;if(!all)return true;}} return false;});
  int b=p+(n%4==2?0:3); printf("n=%d p=%d borne=%d formes=%ld %s sol=%ld noeuds=%ld\n",n,p,(n-b)/2,shapes,good?"ATTEINTE":"NON",good,maxnodes);fflush(stdout);} }
