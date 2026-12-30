// Majoration C60, arithmetique entiere, aucun solveur : DFS sur les 21 comptes libres x (sommets non centres) ; formes exactes fournies par c60_formes.py.
// Chaque r_c doit etre entier ; teste des que ses variables sont fixees. Toutes les solutions de total <= 60 sont enumerees.
#include <bits/stdc++.h>
using namespace std; typedef __int128 L; typedef long long ll; typedef vector<int> V;
int main(){ int q; cin>>q; int k=39; vector<vector<ll>> f(k,vector<ll>(q)); vector<ll> den(k); ll M=1; for(int c=0;c<k;c++){cin>>den[c];ll s=0;for(ll&x:f[c]){cin>>x;s+=x;}assert(s==den[c]); ll g=gcd(M,den[c]); assert((L)M*(den[c]/g)<(L)1e16); M=M/g*den[c];}
  vector<ll> w(q,M); for(int c=0;c<k;c++)for(int i=0;i<q;i++)w[i]+=f[c][i]*(M/den[c]); ll tot=0;for(ll x:w)tot+=x; assert(tot==60*M); printf("libres %d ppcm %lld poids %.3f..%.3f\n",q,M,(double)*min_element(w.begin(),w.end())/M,(double)*max_element(w.begin(),w.end())/M);
  // congruences : r_c lui-meme, et consequences modulo p^a ou des variables disparaissent
  struct Co{vector<ll> a;ll m;}; vector<Co> R; for(int c=0;c<k;c++)for(ll m=den[c];m>1;){ for(ll d=2;d<=den[c];d++)if(den[c]%d==0){Co r{f[c],d};for(ll&x:r.a)x%=d; if(any_of(r.a.begin(),r.a.end(),[](ll x){return x;})&&d<=100000)R.push_back(r); if(d>4000)break;} R.push_back({f[c],den[c]}); break; }
  V ord; vector<char> u(q,0); while((int)ord.size()<q){int b=-1;double bs=-1;for(int i=0;i<q;i++)if(!u[i]){double s=0;for(auto&r:R)if(r.a[i]){int n=0;for(int j=0;j<q;j++)n+=r.a[j]&&!u[j]&&j!=i;s+=pow(0.05,n);}if(s>bs){bs=s;b=i;}}u[b]=1;ord.push_back(b);}
  vector<V> cl(q);for(size_t r=0;r<R.size();r++){int l=-1;for(int p=0;p<q;p++)if(R[r].a[ord[p]])l=p;cl[l].push_back(r);} for(auto&c:cl)sort(c.begin(),c.end(),[&](int a,int b){return R[a].m<R[b].m;});
  vector<ll> x(q,0),lv(q,0);ll nodes=0;map<ll,ll> res;bool uns=true; function<void(int,ll)> rec=[&](int p,ll t){nodes++;lv[p<q?p:q-1]++;if(p==q){assert(t%M==0);res[t/M]++;if(t==60*M)for(ll y:x)uns&=y==1;return;} int i=ord[p];for(ll v=0;t+v*w[i]<=60*M;v++){x[i]=v;bool ok=true;for(int c:cl[p]){L s=0;for(int j=0;j<q;j++)s+=(L)R[c].a[j]*x[j];if(s%R[c].m){ok=false;break;}}if(ok)rec(p+1,t+v*w[i]);}x[i]=0;};
  rec(0,0);printf("noeuds %lld\n",nodes);for(auto&r:res)printf("total %lld : %lld solution(s)\n",r.first,r.second);printf("solutions de total 60 toutes egales a 1 partout : %d\n",uns);}
