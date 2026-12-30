// Compte, sans hypothese de forme, les polyiamants fixes (a translation pres) par aire et perimetre d'aretes.
// matrice de transfert cellule par cellule ; usage: tm PMAX ; sortie: N P compte (P<=PMAX)
#include <bits/stdc++.h>
using namespace std; typedef unsigned long long u; typedef array<u,1> A1;
int PM; struct H{size_t operator()(const string&s)const{return hash<string>()(s);}};
typedef unordered_map<string,map<int,u>> M; // cle = labels W + flag; valeur: (P*1000+N)->compte
map<int,u> res;
static void norm(string&s,int W){char m[64];memset(m,0,64);char c=0;for(int i=0;i<W;i++)if(s[i]){if(!m[(int)s[i]])m[(int)s[i]]=++c;s[i]=m[(int)s[i]];}}
void run(int W,int par){ // cellule (x,y) : type (x+y+par)&1 ; 1 = arete vers le haut, 0 = arete vers le bas
 M cur; string z(W+1,0); cur[z][0]=1;
 for(int y=0;y<PM;y++){ if(cur.empty())break; 
  for(int x=0;x<W;x++){ M nx; bool up=(x+y+par)&1;
   for(auto&kv:cur){const string&s=kv.first; char a=s[x]; char l=x?s[x-1]:0; char fl=s[W];
    for(int o=0;o<2;o++){ string t=s; int dp=0;
      // a : cellule du dessus (x,y-1), voisine par arete seulement si up. aretes comptees une fois
      if(up) dp+=((a!=0)!=(o!=0)); 
      dp+=((l!=0)!=(o!=0)); if(x==W-1)dp+=o;
      if(o){ char lab=0; if(l)lab=l; if(up&&a){ if(lab&&lab!=a){for(int i=0;i<W;i++)if(t[i]==a)t[i]=lab;} else lab=a;}
        if(!lab)lab=50; t[x]=lab; if(!up||!a){ } if(x==0)t[W]|=1; if(x==W-1)t[W]|=2;
        // si a occupee, non reliee ici : sa composante doit survivre
        if(a&&!up){bool ok=false;for(int i=0;i<W;i++)if(i!=x&&s[i]==a)ok=true; if(!ok)continue;}
      } else { t[x]=0; if(a){bool ok=false;for(int i=0;i<W;i++)if(i!=x&&s[i]==a)ok=true; 
          if(!ok){ // composante fermee : fin si seule
            bool other=false; for(int i=0;i<W;i++)if(i!=x&&s[i])other=true;
            if(!other&&(fl&3)==3){ int d=dp; for(auto&v:kv.second){int P=v.first/1000+d; if(P<=PM)res[P*1000+v.first%1000]+=v.second;}}
            continue;}}}
      norm(t,W); map<int,u>*q=nullptr;
      for(auto&v:kv.second){int k=v.first+dp*1000+o; if(k/1000>PM)continue; if(!q)q=&nx[t]; (*q)[k]+=v.second;}
    }}
   cur.swap(nx);
  }
  if(y==0){ string e(W+1,0); cur.erase(e);} 
 }}
int main(int c,char**v){PM=atoi(v[1]); for(int W=1;W<=PM-2+0;W++)for(int p=0;p<2;p++)run(W,p);
 for(auto&r:res)printf("%d %d %llu\n",r.first%1000,r.first/1000,r.second);}
