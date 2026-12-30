// Test sans orientation : chaque centre une fois, x_w=1+t_w copies des sommets de I, t entier >=-1 non nul, somme de t nulle autour de chaque centre
// (partie par partie si un centre porte deux etiquettes). => assemblage de 60 tuiles avec un cycle de longueur 4 (x_w>=2), interdit.
// Sort les cas non elimines : "R masque centre arete(-1 si non coupe)".
#include <bits/stdc++.h>
using namespace std; typedef unsigned long long U; typedef vector<int> V; V adj[60];
struct S{ vector<V> C; vector<V> at; int t[60]; bool as[60]; V vs; long nodes=0;
  bool prop(V q,V&tr){ while(!q.empty()){int c=q.back();q.pop_back(); int s=0,f=0,l=-1; for(int w:C[c]){if(as[w])s+=t[w];else{f++;l=w;}} if(f==0&&s)return false; if(f&&s>f)return false; if(f==1){ if(-s<-1)return false; as[l]=1;t[l]=-s;tr.push_back(l);for(int d:at[l])q.push_back(d);} } return true;}
  bool nz(){for(int w:vs)if(t[w])return true;return false;}
  bool rec(){ if(++nodes>200000) return false; int b=-1,bd=-1; for(int w:vs)if(!as[w]){int k=0;for(int c:at[w])for(int x:C[c])k+=as[x];if(k>bd){bd=k;b=w;}} if(b<0)return nz();
    for(int val:{-1,1,2,0}){ V tr{b};as[b]=1;t[b]=val; if(prop(at[b],tr)&&rec())return true; for(int w:tr)as[w]=0;} return false; }
  bool go(U I,int sc,int e){ C.clear();at.assign(60,V());vs.clear();memset(as,0,sizeof as); for(int v=0;v<60;v++)if(I>>v&1)vs.push_back(v);
    for(int c=0;c<60;c++)if(!(I>>c&1)){V a,b;for(int w:adj[c])if(I>>w&1){if(c==sc&&w==e)b.push_back(w);else a.push_back(w);} for(V*p:{&a,&b})if(!p->empty()){for(int w:*p)at[w].push_back(C.size());C.push_back(*p);}}
    V tr,q; for(size_t i=0;i<C.size();i++)q.push_back(i); if(!prop(q,tr))abort(); nodes=0; if(!rec())return false;
    // verification exacte
    bool pos=false; for(auto&c:C){int s=0;for(int w:c)s+=t[w];if(s)abort();} int tot=0; for(int w:vs){if(t[w]<-1)abort();tot+=t[w];pos|=t[w]>=1;} if(tot||!pos)abort(); return true; } };
int main(){ string k; map<int,array<long,2>> st; S s; while(cin>>k){ if(k=="E"){int a,b;cin>>a>>b;adj[a].push_back(b);adj[b].push_back(a);} else {int z;U u;cin>>z>>u; if(z<23)continue;
   auto one=[&](int c,int e){int key=z*10+(c>=0); bool g=s.go(u,c,e); st[key][g]++; if(!g)printf("R %llu %d %d\n",u,c,e);}; one(-1,-1);
   if(z==24)for(int c=0;c<60;c++)if(!(u>>c&1))for(int e:adj[c])one(c,e);} }
  for(auto&x:st)fprintf(stderr,"|I|=%d %s : elimines %ld, restent %ld\n",x.first/10,x.first%10?"un centre coupe":"sans coupure",x.second[1],x.second[0]); }
