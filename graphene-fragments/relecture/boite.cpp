// TOUS les sous-ensembles (connexes ou non, trous permis) d'une boite W x L de losanges, par (aire, perimetre).
// Aucune hypothese de forme. Etat = W bits. T(w,l) = double difference seconde = ensembles a translation pres de boite exacte w x l.
#include <bits/stdc++.h>
using namespace std; typedef uint32_t T;
int main(int ac,char**av){int PM=atoi(av[1]); int NM=PM*PM/6; int B=PM/2+1; int R=(NM+1)*(PM+1);
 vector<vector<vector<T>>> F(B+1,vector<vector<T>>(B+1,vector<T>(R,0)));
 #pragma omp parallel for schedule(dynamic,1) num_threads(2)
 for(int W=B;W>=1;W--){ size_t S=1u<<W; vector<T> g(S*R,0),t(2*(size_t)R); g[0]=1;
  auto add=[&](T*d,const T*s,int dn,int dp){ for(int n=dn;n<=NM;n++){T*dd=d+n*(PM+1);const T*ss=s+(n-dn)*(PM+1); for(int p=dp;p<=PM;p++)dd[p]+=ss[p-dp];}};
  for(int L=1;L<=B;L++){
   for(int i=0;i<W;i++){ size_t b=1u<<i;
    // U(i,j): voisins D(i-1,j)=bit i-1, D(i,j-1)=bit i ; apres, bit i = U
    for(size_t s=0;s<S;s++) if(!(s&b)){ int l=i?(s>>(i-1)&1):0; T*x=&g[s*R],*y=&g[(s|b)*R]; fill(t.begin(),t.end(),0);
      // ancien bit i =0 (x) ou 1 (y) ; U=0 : aretes = l+old ; U=1 : aretes = (1-l)+(1-old)
      add(&t[0],x,0,l); add(&t[0],y,0,l+1); add(&t[R],x,1,2-l); add(&t[R],y,1,1-l);
      memcpy(x,&t[0],R*sizeof(T)); memcpy(y,&t[R],R*sizeof(T)); }
    // D(i,j): voisin U(i,j)=bit i ; apres, bit i = D
    for(size_t s=0;s<S;s++) if(!(s&b)){ T*x=&g[s*R],*y=&g[(s|b)*R]; fill(t.begin(),t.end(),0);
      add(&t[0],x,0,0); add(&t[0],y,0,1); add(&t[R],x,1,1); add(&t[R],y,1,0);
      if(i==W-1){ // voisin U(W,j) hors boite
        vector<T> q(R,0); add(&q[0],&t[R],0,1); memcpy(&t[R],&q[0],R*sizeof(T)); }
      memcpy(x,&t[0],R*sizeof(T)); memcpy(y,&t[R],R*sizeof(T)); }
   }
   for(size_t s=0;s<S;s++) add(&F[W][L][0],&g[s*R],0,__builtin_popcountll(s));
  }}
 for(int W=0;W<=B;W++)for(int L=0;L<=B;L++)for(int p=0;p<=PM;p++)F[W][L][p]=0; // ensemble vide ignore
 vector<T> C(R,0); auto G=[&](int w,int l,int i)->T{return (w<=0||l<=0)?0:F[w][l][i];}; vector<T> edge(R,0);
 for(int w=1;w<=B;w++)for(int l=1;l<=B;l++)for(int i=PM+1;i<R;i++){ T v=0; int c[3]={1,-2,1}; for(int a=0;a<3;a++)for(int b=0;b<3;b++)v+=(T)(c[a]*c[b])*G(w-a,l-b,i); C[i]+=v; if(w==B||l==B)edge[i]+=v;}
 for(int n=1;n<=NM;n++)for(int p=0;p<=PM;p++)if(C[n*(PM+1)+p]){printf("%d %d %u bord %u\n",n,p,C[n*(PM+1)+p],edge[n*(PM+1)+p]);break;}
}
