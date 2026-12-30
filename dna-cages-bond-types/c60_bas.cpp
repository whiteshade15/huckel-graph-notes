// C60 : aucun étiquetage à K=60-Z types. Entrée : /tmp/coupes.txt (c60_bas.py) et la liste d'ensembles indépendants (représentants).
// 1. les représentants sont complets : somme des tailles d'orbites = nombre total d'ensembles indépendants de taille z (compté à part par récurrence).
// 2. pour chaque ensemble I (non-centres), chaque choix de |I|-Z brins détachés, recherche exhaustive sur le centre des arêtes intérieures.
#include <bits/stdc++.h>
using namespace std; typedef unsigned long long u64; typedef bitset<180> B;
int n=60; vector<array<int,60>> A; vector<pair<int,int>> E; vector<vector<int>> adj(60); int id[60][60];
struct Cut{B a,multi;}; vector<Cut> C; vector<int> rev(180);
u64 nb[60]; map<pair<u64,int>,u64> memo;
u64 cnt(u64 av,int z){ if(z==0) return 1; if(__builtin_popcountll(av)<z) return 0; auto k=make_pair(av,z); auto it=memo.find(k); if(it!=memo.end()) return it->second;
  int v=__builtin_ctzll(av); u64 r=cnt(av&~(1ull<<v),z)+cnt(av&~(1ull<<v)&~nb[v],z-1); return memo[k]=r;}
bool refute(const B&T,const B&F,const B&ban,long&nodes){ nodes++; int best=99; const Cut*bc=0; B notT=~T;
  for(auto&c:C){ if((c.a&F).any()) continue; if((c.multi&ban).any()) continue; int k=(c.a&notT).count(); if(k<best){best=k;bc=&c; if(!k) return true;} }
  if(!bc) return false;
  B u=bc->a&notT; B t=T,f=F;           // brin i faux, les précédents vrais ; tous vrais = coupe complète = réfuté
  for(int i=u._Find_first();i<180;i=u._Find_next(i)){ assert(!f[i]); B t2=t,f2=f; f2[i]=1; t2[rev[i]]=1; if(!refute(t2,f2,ban,nodes)) return false; t[i]=1; f[rev[i]]=1; }
  return true;}
int main(int c,char**v){ int Z=atoi(v[2]),part=atoi(v[3]),P=atoi(v[4]); ifstream in("/tmp/coupes.txt"); string s; int m=0;
  while(in>>s){ if(s=="A"){array<int,60>a;for(int&x:a)in>>x;A.push_back(a);} else if(s=="E"){int a,b;in>>a>>b;E.push_back({a,b});adj[a].push_back(b);adj[b].push_back(a);id[a][b]=m;id[b][a]=m+1;rev[m]=m+1;rev[m+1]=m;m+=2;nb[a]|=1ull<<b;nb[b]|=1ull<<a;}
    else {int k;in>>k;Cut q;vector<int>g(60);vector<pair<int,int>>l;while(k--){int a,b;in>>a>>b;l.push_back({a,b});g[a]++;}for(auto&x:l){q.a[id[x.first][x.second]]=1;if(g[x.first]>1)q.multi[id[x.first][x.second]]=1;}C.push_back(q);} }
  sort(C.begin(),C.end(),[](const Cut&a,const Cut&b){return a.a.count()<b.a.count();});
  ifstream r(v[1]); string line; map<int,u64> orb; vector<u64> I; set<u64> canon;
  while(getline(r,line)) if(line[0]=='I'){ istringstream q(line); char ch;int z;u64 u;q>>ch>>z>>u; if((int)__builtin_popcountll(u)<Z) continue; I.push_back(u); }
  if(part==0){ for(u64 u:I){ for(int x=0;x<60;x++) if(u>>x&1) assert(!(nb[x]&u)); u64 mn=~0ull;int st=0;for(auto&a:A){u64 w=0;for(u64 t=u;t;t&=t-1)w|=1ull<<a[__builtin_ctzll(t)];mn=min(mn,w);st+=w==u;} assert(canon.insert(mn).second); orb[__builtin_popcountll(u)]+=120/st;}
    for(int z=Z;z<=25;z++){u64 t=cnt((1ull<<60)-1,z);printf("taille %d : %llu ensembles, orbites %llu\n",z,t,orb[z]);assert(t==orb[z]);} fflush(stdout); memo.clear(); }
  long cases=0,nodes=0;
  for(size_t i=part;i<I.size();i+=P){ u64 u=I[i]; B T,F; vector<int> arcs; for(int a=0;a<60;a++) if(!(u>>a&1)) for(int b:adj[a]){ arcs.push_back(id[a][b]); if(u>>b&1){T[id[a][b]]=1;F[id[b][a]]=1;} }
    int d=__builtin_popcountll(u)-Z; function<void(size_t,int,B,B,B)> go=[&](size_t k,int left,B t,B f,B ban){ if(!left){cases++; if(!refute(t,f,ban,nodes)){printf("NON REFUTE %llu\n",u);exit(1);} return;}
      for(;k<arcs.size();k++){int a=arcs[k]; if(f[a])continue; B t2=t,f2=f,b2=ban;t2[a]=1;f2[rev[a]]=1;b2[a]=1;go(k+1,left-1,t2,f2,b2);} };
    go(0,d,T,F,B()); }
  printf("partie %d/%d : %ld cas tous refutes, %ld noeuds\n",part,P,cases,nodes);}
