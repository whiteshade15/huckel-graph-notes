// Programmation dynamique par front (ordre lineaire des sites, largeur de chemin), autre methode que l'elimination de l'auteur.
// entree : n m mode ; n poids ; m lignes u v w. mode 0 : min de f ; mode 1 : min pour chaque nombre de 1.
#include <bits/stdc++.h>
using namespace std; typedef int32_t I;
int main(){int n,m,mode;cin>>n>>m>>mode;vector<I>a(n);for(auto&x:a)cin>>x;vector<vector<pair<int,I>>>N(n);for(int i=0;i<m;i++){int u,v;I w;cin>>u>>v>>w;N[u].push_back({v,w});N[v].push_back({u,w});}
 mt19937 R(7);vector<int>best;int bw=99;double bc=1e99;
 for(int it=0;it<4000;it++){vector<int>o,st(n,0),left(n);for(int i=0;i<n;i++)left[i]=N[i].size();set<int>F;int w=0;double c=0;
  for(int k=0;k<n;k++){int bv=-1;double bs=1e9;for(int v=0;v<n;v++)if(!st[v]){if(k&&F.size()){bool ad=0;for(auto&e:N[v])ad|=st[e.first];if(!ad)continue;}
    int d=1;bool self=true;for(auto&e:N[v]){if(!st[e.first])self=false;else if(left[e.first]==1)d--;}if(self)d--;double s=d+1e-3*(R()%1000)*(it%5==0?.9:.5);if(k==0)s=R()%1000;if(s<bs)bs=s,bv=v;}
   int v=bv;st[v]=1;o.push_back(v);F.insert(v);w=max(w,(int)F.size());c+=pow(2.,F.size());for(auto&e:N[v]){left[v]--;/*recalc below*/}
   left[v]=0;for(auto&e:N[v])if(!st[e.first])left[v]++;for(auto&e:N[v])if(st[e.first]){left[e.first]--;}
   for(auto i=F.begin();i!=F.end();)if(left[*i]==0)i=F.erase(i);else ++i;}
  if(c<bc)bc=c,bw=w,best=o;}
 fprintf(stderr,"largeur max du front %d, etats %.0f\n",bw,bc);
 int L=mode?n+1:1;const I INF=1<<29;vector<int>F;vector<vector<I>>T(L);T[0]={0};for(int p=1;p<L;p++)T[p]={INF};vector<int>st(n,0);
 for(int v:best){int s=F.size();vector<pair<int,I>>e;for(auto&x:N[v])for(int j=0;j<s;j++)if(F[j]==x.first)e.push_back({j,x.second});
  vector<vector<I>>U(L,vector<I>(2u<<s,INF));
  for(int p=0;p<L;p++)for(unsigned q=0;q<(1u<<s);q++){I t=T[p][q];if(t>=INF)continue;for(int b=0;b<2;b++){I c=t+(b?a[v]:0);for(auto&x:e)if(((q>>x.first)&1)==(unsigned)b)c+=x.second;int pp=mode?p+b:0;auto&z=U[pp][q|(unsigned)b<<s];if(c<z)z=c;}}
  F.push_back(v);st[v]=1;
  for(int j=(int)F.size()-1;j>=0;j--){bool done=true;for(auto&x:N[F[j]])done&=st[x.first];if(!done)continue;int S=F.size();
   for(auto&t:U){vector<I>r(1u<<(S-1),INF);for(unsigned q=0;q<(1u<<S);q++){unsigned k=(q&((1u<<j)-1))|((q>>(j+1))<<j);r[k]=min(r[k],t[q]);}t.swap(r);}F.erase(F.begin()+j);}
  T.swap(U);}
 if(mode)for(int p=0;p<L;p++)printf("%d:%d ",p,T[p][0]);else printf("min %d",T[0][0]);puts("");}
