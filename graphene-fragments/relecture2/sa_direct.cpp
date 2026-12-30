// Compte direct des mots fixes par reflexion : w(j+p)=w(j)+6, w(e-j)+w(j)=kappa, e in {0,1}; par type et nombre d'inversions.
// usage: sa_direct p kappa K  -> lignes "a0..a5 : coefs 0..K" ; aucune hypothese sur e selon la parite des blocs.
#include <bits/stdc++.h>
using namespace std; typedef long long ll; int p,ka,K,R; map<array<int,6>,vector<ll>> T; vector<int> pos,mir; vector<pair<int,int>> pl;
int cd(int a,int b){return a>0?(a+b-1)/b:0;}
int pr(int i,int wi,int j,int wj){if(i>j){swap(i,j);swap(wi,wj);} // #m : paire (i, j+mp) inversee
  if(wi>wj)return cd(wi-wj,6); if(wj>wi)return cd(wj-wi,6)-1; return 0;}
int add(int i,int w){int s=0;for(auto&q:pl)s+=pr(q.first,q.second,i,w);pl.push_back({i,w});return s;}
void rec(size_t t,int inv){if(inv>K)return; if(t==pos.size()){array<int,6>a{};for(auto&q:pl)a[((q.second%6)+6)%6]++;auto&v=T[a];v.resize(K+1);v[inv]++;return;}
 for(int v=-R;v<=R;v++){int j=pos[t],s=add(j,v),mj=mir[t]; // mj = e-j ramene dans [1,p]
   int raw=mj,val=ka-v; int r=((raw-1)%p+p)%p+1; val+=6*((r-raw)/p); s+=add(r,val); rec(t+1,inv+s); pl.pop_back();pl.pop_back();}}
int main(int c,char**v){p=atoi(v[1]);ka=atoi(v[2]);K=atoi(v[3]);R=3*K+20;
 for(int e=0;e<2;e++){pos.clear();mir.clear();pl.clear();bool ok=true;int base=0;
  for(int j=1;j<=p;j++){int r=(((e-j-1)%p)+p)%p+1; if(r==j){ // w(j)+w(e-j)=ka, w(e-j)=w(j)+6*(e-2j)/p
      int z=ka-6*((e-2*j)/p); if(z&1){ok=false;break;} base+=add(j,z/2);} else if(j<r){pos.push_back(j);mir.push_back(e-j);} }
  if(ok)rec(0,base);}
 for(auto&t:T){for(int x:t.first)printf("%d ",x);printf(":");for(ll x:t.second)printf(" %lld",x);puts("");}}
