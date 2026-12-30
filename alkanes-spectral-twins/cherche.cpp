// Groupes alkyles a k carbones (racine = carbone de valence libre). Cherche les paires R1,R2 echangeables.
// Niveau S2 : det(xI+yDeg+zA) de R et de R prive de la racine, en 2 points au hasard mod 2^61-1.
// Puis, dans chaque classe S2, matrices denses mod p : M = xI+yDeg+zA+wD (+u diag(prof)), det et Gram de V=[e_r,1,a].
// usage: ./cherche kmax
#include <bits/stdc++.h>
using namespace std; typedef unsigned long long u64; typedef __uint128_t u128;
const u64 P=(1ULL<<61)-1; u64 mul(u64 a,u64 b){u128 c=(u128)a*b;u64 r=(c&P)+(u64)(c>>61);return r>=P?r-P:r;}
u64 add(u64 a,u64 b){a+=b;return a>=P?a-P:a;} u64 sub(u64 a,u64 b){return a>=b?a-b:a+P-b;}
u64 pw(u64 a,u64 e){u64 r=1;for(;e;e>>=1,a=mul(a,a))if(e&1)r=mul(r,a);return r;} u64 inv(u64 a){return pw(a,P-2);}
struct T{int c[3];u64 p[2],q[2];}; vector<vector<T>> V; // indices globaux: (taille<<26|idx), -1 vide
vector<T> &sz(int k){return V[k];} const T&get(int id){return V[id>>26][id&((1<<26)-1)];}
u64 X[2],Y[2],Z2[2];
T mk(int a,int b,int c){T t;t.c[0]=a;t.c[1]=b;t.c[2]=c;int d=1;for(int i=0;i<3;i++)d+=t.c[i]>=0;
 for(int h=0;h<2;h++){u64 p[3]={1,1,1},q[3]={0,0,0};for(int i=0;i<3;i++)if(t.c[i]>=0){p[i]=get(t.c[i]).p[h];q[i]=get(t.c[i]).q[h];}
 u64 Q=mul(mul(p[0],p[1]),p[2]);u64 s=add(add(mul(q[0],mul(p[1],p[2])),mul(q[1],mul(p[0],p[2]))),mul(q[2],mul(p[0],p[1])));
 t.q[h]=Q;t.p[h]=sub(mul(add(X[h],mul(Y[h],d)),Q),mul(Z2[h],s));}return t;}
string str(int id){if(id<0)return "";const T&t=get(id);string s="C";vector<int>k;for(int i=0;i<3;i++)if(t.c[i]>=0)k.push_back(t.c[i]);
 for(size_t i=0;i<k.size();i++){if(i+1<k.size())s+="("+str(k[i])+")";else s+=str(k[i]);}return s;}
void build(int id,int par,int dep,vector<int>&pa,vector<int>&de,bool H){int me=pa.size();pa.push_back(par);de.push_back(dep);const T&t=get(id);
 for(int i=0;i<3;i++){if(t.c[i]>=0)build(t.c[i],me,dep+1,pa,de,H);else if(H){pa.push_back(me);de.push_back(dep+1);}}}
// signature dense
vector<u64> sig(int id,bool H,u64 x,u64 y,u64 z,u64 w,u64 u){vector<int>pa,de;build(id,-1,0,pa,de,H);int n=pa.size();
 vector<vector<int>>D(n,vector<int>(n,0));for(int i=1;i<n;i++)for(int j=0;j<i;j++)D[i][j]=D[j][i]=D[pa[i]][j]+1;
 vector<int>dg(n,1);for(int i=1;i<n;i++)dg[pa[i]]++;
 int m=n+3;vector<vector<u64>>M(m,vector<u64>(m,0));for(int i=0;i<n;i++){for(int j=0;j<n;j++)M[i][j]=i==j?add(add(x,mul(y,dg[i])),mul(u,de[i])):add(mul(w,D[i][j]),D[i][j]==1?z:0);
  M[i][n]=M[n][i]=i==0;M[i][n+1]=M[n+1][i]=1;M[i][n+2]=M[n+2][i]=de[i];}
 u64 det=1;for(int i=0;i<n;i++){int r=i;while(r<n&&!M[r][i])r++;if(r==n){det=0;break;}if(r!=i){swap(M[r],M[i]);det=sub(0,det);}det=mul(det,M[i][i]);u64 iv=inv(M[i][i]);
  for(int a=i+1;a<m;a++)if(M[a][i]){u64 f=mul(M[a][i],iv);for(int b=i;b<m;b++)M[a][b]=sub(M[a][b],mul(f,M[i][b]));}}
 vector<u64>o={det};for(int a=(z==0);a<3;a++)for(int b=a;b<3;b++)o.push_back(M[n+a][n+b]);return o;}
int main(int c,char**v){int K=atoi(v[1]);mt19937_64 g(20261230);auto R=[&]{return g()%P;};for(int h=0;h<2;h++){X[h]=R();Y[h]=R();u64 z=R();Z2[h]=mul(z,z);}
 u64 par[5];for(auto&a:par)a=R();
 V.resize(K+1);V[1].push_back(mk(-1,-1,-1));
 for(int k=2;k<=K;k++){auto&W=V[k];int r=k-1;for(int a=r;a>=1;a--)for(int b=min(a,r-a);b>=0;b--){int cc=r-a-b;if(cc>b)continue;
   for(int i=0;i<(int)V[a].size();i++){int ia=a<<26|i;if(!b){W.push_back(mk(ia,-1,-1));continue;}
    int je=a==b?i+1:V[b].size();for(int j=0;j<je;j++){int ib=b<<26|j;if(!cc){W.push_back(mk(ia,ib,-1));continue;}
     int le=cc==b?j+1:V[cc].size();for(int l=0;l<le;l++)W.push_back(mk(ia,ib,cc<<26|l));}}}
  int n=W.size();vector<int>o(n);iota(o.begin(),o.end(),0);auto key=[&](int i){return tie(W[i].p[0],W[i].q[0],W[i].p[1],W[i].q[1]);};
  sort(o.begin(),o.end(),[&](int i,int j){return key(i)<key(j);});
  // tests independants dans chaque classe S2
  const char*nom[]={"D","D+H","Deg&D","Deg&D+H","A&Deg,1,prof","tout","tout+H","WienerPoly"};const int NT=8;long s2=0,cnt[256]={0};map<int,vector<string>>ex;string ex2;map<int,long>combo;
  for(int i=0;i<n;){int j=i+1;while(j<n&&key(o[j])==key(o[i]))j++;if(j-i>1){s2+=j-i;if(ex2.empty())ex2=str(k<<26|o[i])+"  "+str(k<<26|o[i+1]);
    vector<vector<vector<u64>>>S;for(int t=i;t<j;t++){int id=k<<26|o[t];u64 x=par[0],y=par[1],z=par[2],w=par[3];
      vector<vector<u64>>r={sig(id,0,x,0,0,w,0),sig(id,1,x,0,0,w,0),sig(id,0,x,y,0,w,0),sig(id,1,x,y,0,w,0),sig(id,0,x,y,z,0,0),sig(id,0,x,y,z,w,0),sig(id,1,x,y,z,w,0)};
      vector<int>pa,de;build(id,-1,0,pa,de,0);int m=pa.size();vector<u64>h(4*m+8,0);vector<vector<int>>D(m,vector<int>(m,0));for(int p=0;p<m;p++){h[de[p]]++;for(int q=0;q<p;q++){D[p][q]=D[q][p]=D[pa[p]][q]+1;h[m+D[p][q]]++;}}r.push_back(h);S.push_back(r);}
    for(int p=0;p<j-i;p++)for(int q=0;q<p;q++){int f=0;for(int t=0;t<NT;t++)if(S[p][t]==S[q][t])f|=1<<t;combo[f]++;if(ex[f].size()<2)ex[f].push_back(str(k<<26|o[i+p])+"  "+str(k<<26|o[i+q]));}}
   i=j;}
  printf("k=%d alkyles=%d dans une classe S2=%ld paires par combinaison:\n",k,n,s2);
  for(auto&e:combo){printf("   %ld : S2",e.second);for(int t=0;t<NT;t++)if(e.first>>t&1)printf(" + %s",nom[t]);puts("");if(e.first)for(auto&x:ex[e.first])printf("        %s\n",x.c_str());else printf("        %s\n",ex[0][0].c_str());}
  fflush(stdout);}
}
