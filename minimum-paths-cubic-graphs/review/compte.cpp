// Relecture : lit graph6 (n<=62 en liste d'adjacence), pn(G) = n + somme sur les aretes "du milieu"... version simple :
// chaque chemin non trivial est compte une fois, depuis son extremite de plus petit indice. Sort min et nb de minimiseurs, + 2e valeur.
#include <bits/stdc++.h>
using namespace std;typedef long long ll;int n;vector<int>a[64];bool in[64];ll cnt;int s0;
void w(int u){in[u]=1;for(int v:a[u])if(!in[v]){if(v>s0)cnt++;w(v);}in[u]=0;}
int main(){string s;ll best=1e18,sec=1e18,N=0;vector<string>arg;while(getline(cin,s)){N++;n=s[0]-63;for(int i=0;i<n;i++)a[i].clear();int k=0;for(int j=1;j<n;j++)for(int i=0;i<j;i++,k++)if((s[1+k/6]-63)>>(5-k%6)&1){a[i].push_back(j);a[j].push_back(i);}
 cnt=n;for(s0=0;s0<n&&cnt<=sec;s0++)w(s0);if(cnt<best){sec=best;best=cnt;arg={s};}else if(cnt==best)arg.push_back(s);else sec=min(sec,cnt);}
 printf("n=%d graphes=%lld min=%lld minimiseurs=%zu deuxieme=%lld",n,N,best,arg.size(),sec);for(auto&x:arg)printf(" %s",x.c_str());puts("");}
