// Enumeration exhaustive : P=19 avec <=2 Pn-Pn  =>  contient un ensemble independant de >=17 sites (oter un bout par liaison).
#include <bits/stdc++.h>
using namespace std; typedef unsigned long long U; U A[46]; long long nI[47]; int best=99; long long nb=0,nex=0; vector<U> I17; 
void rec(U cand,U s,int c){ if(c==17){I17.push_back(s);return;} if(c+__builtin_popcountll(cand)<17)return;
 // borne par couplage glouton
 {U r=cand;int b=0;while(r){int v=__builtin_ctzll(r);r&=r-1;U q=A[v]&r;b++;if(q)r&=~(q&-q);}if(c+b<17)return;}
 int v=__builtin_ctzll(cand);cand&=~(1ull<<v);rec(cand&~A[v],s|1ull<<v,c+1);rec(cand,s,c);}
int main(){int m;cin>>m;while(m--){int a,b;cin>>a>>b;A[a]|=1ull<<b;A[b]|=1ull<<a;}rec((1ull<<46)-1,0,0);printf("ensembles independants de taille 17 : %zu\n",I17.size());
 auto ed=[&](U s){int e=0;for(U r=s;r;r&=r-1)e+=__builtin_popcountll(A[__builtin_ctzll(r)]&s);return e/2;};map<int,long long>H;
 for(U s:I17)for(int a=0;a<46;a++)if(!(s>>a&1))for(int b=a+1;b<46;b++)if(!(s>>b&1))H[ed(s|1ull<<a|1ull<<b)]++;
 for(auto&p:H)printf("ajout de 2 sites, Pn-Pn=%d : %lld\n",p.first,p.second);}
