// Table : alcanes a n carbones ayant un isomere indiscernable. usage ./table nmax
#include <bits/stdc++.h>
using namespace std; typedef unsigned long long u64; typedef __uint128_t u128;
const u64 P=(1ULL<<61)-1; u64 mul(u64 a,u64 b){u128 c=(u128)a*b;u64 r=(c&P)+(u64)(c>>61);return r>=P?r-P:r;}
u64 add(u64 a,u64 b){a+=b;return a>=P?a-P:a;} u64 sub(u64 a,u64 b){return a>=b?a-b:a+P-b;}
u64 pw(u64 a,u64 e){u64 r=1;for(;e;e>>=1,a=mul(a,a))if(e&1)r=mul(r,a);return r;} u64 inv(u64 a){return pw(a,P-2);}
struct T{int c[3];u64 p[3],q[3];}; vector<vector<T>> V; // indices globaux: (taille<<26|idx), -1 vide
vector<T> &sz(int k){return V[k];} const T&get(int id){return V[id>>26][id&((1<<26)-1)];}
u64 X[3],Y[3],Z2[3];
T mk(int a,int b,int c){T t;t.c[0]=a;t.c[1]=b;t.c[2]=c;int d=1;for(int i=0;i<3;i++)d+=t.c[i]>=0;
 for(int h=0;h<3;h++){u64 p[3]={1,1,1},q[3]={0,0,0};for(int i=0;i<3;i++)if(t.c[i]>=0){p[i]=get(t.c[i]).p[h];q[i]=get(t.c[i]).q[h];}
 u64 Q=mul(mul(p[0],p[1]),p[2]);u64 s=add(add(mul(q[0],mul(p[1],p[2])),mul(q[1],mul(p[0],p[2]))),mul(q[2],mul(p[0],p[1])));
 t.q[h]=Q;t.p[h]=sub(mul(add(X[h],mul(Y[h],d)),Q),mul(Z2[h],s));}return t;}
string str(int id){if(id<0)return "";const T&t=get(id);string s="C";vector<int>k;for(int i=0;i<3;i++)if(t.c[i]>=0)k.push_back(t.c[i]);
 for(size_t i=0;i<k.size();i++){if(i+1<k.size())s+="("+str(k[i])+")";else s+=str(k[i]);}return s;}
void build(int id,int par,int dep,vector<int>&pa,vector<int>&de,bool H){int me=pa.size();pa.push_back(par);de.push_back(dep);const T&t=get(id);
 for(int i=0;i<3;i++){if(t.c[i]>=0)build(t.c[i],me,dep+1,pa,de,H);else if(H){pa.push_back(me);de.push_back(dep+1);}}}
vector<u64> sig(int id,bool H,u64 x,u64 y,u64 z,u64 w,u64 u){vector<int>pa,de;build(id,-1,0,pa,de,H);int n=pa.size();
 vector<vector<int>>D(n,vector<int>(n,0));for(int i=1;i<n;i++)for(int j=0;j<i;j++)D[i][j]=D[j][i]=D[pa[i]][j]+1;
 vector<int>dg(n,1);for(int i=1;i<n;i++)dg[pa[i]]++;
 int m=n+3;vector<vector<u64>>M(m,vector<u64>(m,0));for(int i=0;i<n;i++){for(int j=0;j<n;j++)M[i][j]=i==j?add(add(x,mul(y,dg[i])),mul(u,de[i])):add(mul(w,D[i][j]),D[i][j]==1?z:0);
  M[i][n]=M[n][i]=i==0;M[i][n+1]=M[n+1][i]=1;M[i][n+2]=M[n+2][i]=de[i];}
 u64 det=1;for(int i=0;i<n;i++){int r=i;while(r<n&&!M[r][i])r++;if(r==n){det=0;break;}if(r!=i){swap(M[r],M[i]);det=sub(0,det);}det=mul(det,M[i][i]);u64 iv=inv(M[i][i]);
  for(int a=i+1;a<m;a++)if(M[a][i]){u64 f=mul(M[a][i],iv);for(int b=i;b<m;b++)M[a][b]=sub(M[a][b],mul(f,M[i][b]));}}
 vector<u64>o={det};for(int a=(z==0);a<3;a++)for(int b=a;b<3;b++)o.push_back(M[n+a][n+b]);return o;}

struct F{int a[4];u64 h[3];}; // centre = sommet (a[0..3]) ou arete (a[3]=-2)
void addb(vector<int>&pa,vector<int>&de,int id){build(id,0,1,pa,de,0);}
vector<vector<int>> dist(const F&f,vector<int>&dg){vector<int>pa,de;if(f.a[3]==-2){build(f.a[0],-1,0,pa,de,0);build(f.a[1],0,1,pa,de,0);}
 else{pa.push_back(-1);de.push_back(0);for(int i=0;i<4;i++)if(f.a[i]>=0)build(f.a[i],0,1,pa,de,0);}
 int n=pa.size();dg.assign(n,0);vector<vector<int>>D(n,vector<int>(n,0));for(int i=1;i<n;i++){dg[i]++;dg[pa[i]]++;for(int j=0;j<i;j++)D[i][j]=D[j][i]=D[pa[i]][j]+1;}return D;}
string name(const F&f){if(f.a[3]==-2)return str(f.a[0]).substr(0,1)+"("+str(f.a[1])+")"+str(f.a[0]).substr(1);string s="C";vector<int>k;for(int i=0;i<4;i++)if(f.a[i]>=0)k.push_back(f.a[i]);for(size_t i=0;i<k.size();i++)s+=i+1<k.size()?"("+str(k[i])+")":str(k[i]);return s;}
u64 det(vector<vector<u64>>M){int n=M.size();u64 d=1;for(int i=0;i<n;i++){int r=i;while(r<n&&!M[r][i])r++;if(r==n)return 0;if(r!=i){swap(M[r],M[i]);d=sub(0,d);}d=mul(d,M[i][i]);u64 iv=inv(M[i][i]);for(int a=i+1;a<n;a++)if(M[a][i]){u64 f=mul(M[a][i],iv);for(int b=i;b<n;b++)M[a][b]=sub(M[a][b],mul(f,M[i][b]));}}return d;}
int main(int c,char**v){int K=atoi(v[1]);mt19937_64 g(777);auto R=[&]{return g()%P;};
 for(int h=0;h<3;h++){X[h]=R();u64 z=R();Z2[h]=mul(z,z);Y[h]=R();} Y[1]=0; Y[2]=1;Z2[2]=1;X[2]=sub(0,X[2]); // 0 : general, 1 : A, 2 : L - lambda
 u64 q1=R(),q2=R(),q3=R(),q4=R();
 V.resize(K/2+1);V[1].push_back(mk(-1,-1,-1));
 for(int k=2;k<=K/2;k++){auto&W=V[k];int r=k-1;for(int a=r;a>=1;a--)for(int b=min(a,r-a);b>=0;b--){int cc=r-a-b;if(cc>b)continue;
   for(int i=0;i<(int)V[a].size();i++){int ia=a<<26|i;if(!b){W.push_back(mk(ia,-1,-1));continue;}
    int je=a==b?i+1:V[b].size();for(int j=0;j<je;j++){int ib=b<<26|j;if(!cc){W.push_back(mk(ia,ib,-1));continue;}
     int le=cc==b?j+1:V[cc].size();for(int l=0;l<le;l++)W.push_back(mk(ia,ib,cc<<26|l));}}}}
 for(int n=4;n<=K;n++){vector<F>A;
  auto put=[&](int a,int b,int cc,int d){F f;f.a[0]=a;f.a[1]=b;f.a[2]=cc;f.a[3]=d;int id[4]={a,b,cc,d};
   for(int h=0;h<3;h++){if(d==-2){const T&s=get(a),&t=get(b);f.h[h]=sub(mul(s.p[h],t.p[h]),mul(Z2[h],mul(s.q[h],t.q[h])));continue;}
    u64 Q=1,S=0;int dg=0;for(int i=0;i<4;i++)if(id[i]>=0){dg++;const T&t=get(id[i]);S=add(mul(S,t.p[h]),mul(Q,t.q[h]));Q=mul(Q,t.p[h]);}
    f.h[h]=sub(mul(add(X[h],mul(Y[h],dg)),Q),mul(Z2[h],S));}A.push_back(f);};
  if(n%2==0){int h=n/2,m=V[h].size();for(int i=0;i<m;i++)for(int j=0;j<=i;j++)put(h<<26|i,h<<26|j,-1,-2);}
  int M=(n-1)/2;for(int a=M;a>=1;a--)for(int b=a;b>=1;b--)for(int cc=b;cc>=0;cc--){int d=n-1-a-b-cc;if(d<0||d>cc)continue;
   for(int i=0;i<(int)V[a].size();i++){int je=a==b?i+1:V[b].size();for(int j=0;j<je;j++){if(!cc){put(a<<26|i,b<<26|j,-1,-1);continue;}
    int le=cc==b?j+1:V[cc].size();for(int l=0;l<le;l++){if(!d){put(a<<26|i,b<<26|j,cc<<26|l,-1);continue;}
     int te=d==cc?l+1:V[d].size();for(int t=0;t<te;t++)put(a<<26|i,b<<26|j,cc<<26|l,d<<26|t);}}}}
  size_t N=A.size();long cA=0,cL=0,cG=0,cAll=0;string ex;
  auto cnt=[&](int h){vector<u64>k(N);for(size_t i=0;i<N;i++)k[i]=A[i].h[h];sort(k.begin(),k.end());long r=0;for(size_t i=0;i<N;){size_t j=i+1;while(j<N&&k[j]==k[i])j++;if(j-i>1)r+=j-i;i=j;}return r;};
  cA=cnt(1);cL=cnt(2);sort(A.begin(),A.end(),[](const F&x,const F&y){return x.h[0]<y.h[0];});
  for(size_t i=0;i<N;){size_t j=i+1;while(j<N&&A[j].h[0]==A[i].h[0])j++;if(j-i>1){cG+=j-i;map<vector<u64>,vector<size_t>>m;
    for(size_t t=i;t<j;t++){vector<int>dg;auto D=dist(A[t],dg);int s=D.size();vector<u64>k(s,0);for(int a=0;a<s;a++)for(int b=0;b<a;b++)k[D[a][b]]++;
     vector<vector<u64>>M1(s,vector<u64>(s)),M2;for(int a=0;a<s;a++)for(int b=0;b<s;b++)M1[a][b]=a==b?q1:D[a][b];k.push_back(det(M1));
     vector<int>o;for(int a=0;a<s;a++)for(int e=dg[a];e<4;e++)o.push_back(a);int f=s+o.size();M2.assign(f,vector<u64>(f));
     auto at=[&](int a){return a<s?a:o[a-s];};for(int a=0;a<f;a++)for(int b=0;b<f;b++)M2[a][b]=a==b?(a<s?q2:q3):D[at(a)][at(b)]+(a>=s)+(b>=s);k.push_back(det(M2));m[k].push_back(t);}
    for(auto&e:m)if(e.second.size()>1){cAll+=e.second.size();if(ex.empty())ex=name(A[e.second[0]])+"   "+name(A[e.second[1]]);}}
   i=j;}
  printf("n=%d isomeres=%zu avec jumeau: A=%ld L=%ld general=%ld tout(+D,D+H,Deg&D+H,Wiener)=%ld  %s\n",n,N,cA,cL,cG,cAll,ex.c_str());fflush(stdout);}
}
