// Enumeration exhaustive des ensembles CONNEXES de n sites, demi-surface <= S.  Un des Z est <= S/3 : axe z.
// Projection P = polyomino connexe, |P|<=Zz<=S/3. Couches = sous-ensembles de P. Aucune inegalite de la section 5.
#include <bits/stdc++.h>
using namespace std; typedef vector<pair<int,int>> Poly; int n,S,pm; 
long long nsol,nconn,ndeg2,nham,nminZ; map<vector<array<int,3>>,int> canon; 
vector<int> hp,pc; vector<int> G; int K; Poly P; vector<int> st;
bool ham(vector<array<int,3>>&s){ int m=s.size(); map<array<int,3>,int>id;for(int i=0;i<m;i++)id[s[i]]=i; vector<vector<int>>ad(m);
 for(int i=0;i<m;i++)for(int d=0;d<3;d++)for(int e:{-1,1}){auto q=s[i];q[d]+=e;auto it=id.find(q);if(it!=id.end())ad[i].push_back(it->second);}
 vector<char>u(m,0);long long bud=50000000;function<bool(int,int)>f=[&](int x,int k)->bool{ if(--bud<0){puts("BUDGET");exit(1);} if(k==m){for(int y:ad[x])if(y==0)return true;return false;} 
  for(int y=0;y<m;y++)if(!u[y]){int c=0;for(int z:ad[y])if(!u[z]||z==x||z==0)c++;if(c<2)return false;}
  for(int y:ad[x])if(!u[y]){u[y]=1;if(f(y,k+1))return true;u[y]=0;}return false;}; u[0]=1;return f(0,1);}
void leaf(int cz,int cxy){ nsol++; vector<array<int,3>>s; for(int z=0;z<(int)st.size();z++)for(int i=0;i<K;i++)if(st[z]>>i&1)s.push_back({P[i].first,P[i].second,z});
 set<array<int,3>>T(s.begin(),s.end()),V;vector<array<int,3>>q{s[0]};V.insert(s[0]);int mind=6;
 for(auto&a:s){int c=0;for(int d=0;d<3;d++)for(int e:{-1,1}){auto b=a;b[d]+=e;c+=T.count(b);}mind=min(mind,c);}
 while(q.size()){auto a=q.back();q.pop_back();for(int d=0;d<3;d++)for(int e:{-1,1}){auto b=a;b[d]+=e;if(T.count(b)&&V.insert(b).second)q.push_back(b);}}
 if(V.size()!=s.size())return; nconn++; 
 // forme canonique sous les 48 isometries
 vector<array<int,3>>best; int pr[3]={0,1,2}; do for(int sg=0;sg<8;sg++){ vector<array<int,3>>t;array<int,3>mn={99,99,99};for(auto&a:s){array<int,3>b;for(int d=0;d<3;d++){b[d]=(sg>>d&1)?-a[pr[d]]:a[pr[d]];mn[d]=min(mn[d],b[d]);}t.push_back(b);}
  for(auto&b:t)for(int d=0;d<3;d++)b[d]-=mn[d]; sort(t.begin(),t.end()); if(best.empty()||t<best)best=t;} while(next_permutation(pr,pr+3));
 if(canon.count(best))return; int r=mind<2?0:(ham(s)?2:1); canon[best]=r; }
void go(int k,int cz,int cxy,int cov){ if(k==n){ if(cov==(1<<K)-1&&cz+cxy<=S&&cz<=pm)leaf(cz,cxy);return;}
 int miss=K-__builtin_popcount(cov); int R=n-k; 
 for(int m=1;m<(1<<K);m++){ if(pc[m]>R)continue; int prev=st.empty()?0:st.back(); if(!st.empty()&&!(m&prev))continue; // connexe => couches consecutives ont une verticale commune
  int z=cz+__builtin_popcount(m&~prev); int ms=K-__builtin_popcount(cov|m); if(z+ms>pm)continue; int x=cxy+hp[m]; if(z+ms+x+G[R-pc[m]]>S)continue;
  st.push_back(m);go(k+pc[m],z,x,cov|m);st.pop_back();}}
int main(int c,char**v){ n=atoi(v[1]);S=atoi(v[2]);pm=S/3; set<Poly> cur{{{0,0}}}; 
 for(int k=1;k<=pm;k++){ // polyominos libres
  set<Poly> fr; for(auto&p:cur){Poly b;for(int g=0;g<8;g++){Poly t;int mx=99,my=99;for(auto[x,y]:p){int X=x,Y=y;if(g&1)X=-X;if(g&2)Y=-Y;if(g&4)swap(X,Y);t.push_back({X,Y});mx=min(mx,X);my=min(my,Y);}for(auto&[x,y]:t)x-=mx,y-=my;sort(t.begin(),t.end());if(b.empty()||t<b)b=t;}fr.insert(b);}
  int w=0; for(auto&p:fr){P=p;K=k;hp.assign(1<<K,0);pc.assign(1<<K,0);map<pair<int,int>,int>id;for(int i=0;i<K;i++)id[P[i]]=i;
   for(int m=1;m<(1<<K);m++){pc[m]=__builtin_popcount(m);for(int i=0;i<K;i++)if(m>>i&1){auto a=id.find({P[i].first+1,P[i].second});if(a==id.end()||!(m>>a->second&1))hp[m]++;a=id.find({P[i].first,P[i].second+1});if(a==id.end()||!(m>>a->second&1))hp[m]++;}}
   G.assign(n+1,1e6);G[0]=0;vector<int>bm(K+1,1e6);for(int m=1;m<(1<<K);m++)bm[pc[m]]=min(bm[pc[m]],hp[m]);for(int q=1;q<=n;q++)for(int s=1;s<=min(K,q);s++)G[q]=min(G[q],G[q-s]+bm[s]);
   st.clear();go(0,0,0,0);w++;}
  printf("|P|=%d libres=%d  solutions cumulees=%lld connexes=%lld classes=%zu\n",k,w,nsol,nconn,canon.size());fflush(stdout);
  set<Poly>nx;for(auto&p:cur){set<pair<int,int>>s(p.begin(),p.end());for(auto[x,y]:p)for(auto[dx,dy]:{pair{1,0},pair{-1,0},pair{0,1},pair{0,-1}}){pair<int,int>q{x+dx,y+dy};if(s.count(q))continue;Poly t=p;t.push_back(q);int mx=99,my=99;for(auto[a,b]:t)mx=min(mx,a),my=min(my,b);for(auto&[a,b]:t)a-=mx,b-=my;sort(t.begin(),t.end());nx.insert(t);}} cur=nx; }
 int a=0,b=0,d=0;for(auto&[s,r]:canon){a+=r==0;b+=r==1;d+=r==2;} printf("n=%d demi-surface<=%d : classes=%zu ; avec site de degre<2: %d ; degre>=2 sans cycle: %d ; hamiltoniennes: %d\n",n,S,canon.size(),a,b,d);
 if(canon.size()<6)for(auto&[s,r]:canon){for(auto&q:s)printf("(%d%d%d)",q[0],q[1],q[2]);puts("");}}
