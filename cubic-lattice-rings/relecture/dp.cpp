// Fait 1 sans l'article: min demi-surface = min_p p+min{sum h(n_i): n_i<=p, sum=n}; compare sigma et delta3 (PCR litterale)
#include <bits/stdc++.h>
using namespace std; typedef long long ll;
ll h(ll m){ if(!m) return 0; ll s=1; while(s*s<4*m) s++; return s;}
ll pw(ll b,int e){ll r=1;while(e-->0)r*=b;return r;}
ll cub(ll m,int l,int d){return pw(m+1,l)*pw(m,d-l);}
ll delta3(ll n){ ll S=0; for(int i=3;i>=1&&n>0;i--){ ll bm=0;int bl=0; 
   for(ll m=1;pw(m,i)<=n;m++) for(int l=0;l<i;l++) if(cub(m,l,i)<=n && cub(m,l,i)>=cub(max(bm,1LL),bm?bl:0,i)){bm=m;bl=l;}
   if(bl) S+=bl*cub(bm,bl-1,i-1); S+=(i-bl)*cub(bm,bl,i-1); n-=cub(bm,bl,i);} return S;}
ll sigma(ll n){ ll B=0,be=0; for(ll a=1;a*a*a<=n;a++){ll d[3][3]={{a,a,a},{a,a,a+1},{a,a+1,a+1}}; for(auto&t:d){ll v=t[0]*t[1]*t[2]; if(v<=n&&v>=B){B=v;be=t[0]*t[1]+t[1]*t[2]+t[0]*t[2];}}} return be+h(n-B);}
int main(int c,char**v){ int N=atoi(v[1]); vector<int>F(N+1,1e9),M(N+1,1e9),s(N+1); F[0]=0;
 int mx=0; for(int n=1;n<=N;n++){s[n]=sigma(n);mx=max(mx,s[n]);}
 for(int p=1;p<=mx;p++){int hp=h(p); for(int n=p;n<=N;n++)F[n]=min(F[n],F[n-p]+hp); for(int n=1;n<=N;n++)M[n]=min(M[n],p+F[n]);}
 int b1=0,b2=0; for(int n=1;n<=N;n++){ if(M[n]!=s[n]){if(!b1++)printf("DP!=sigma n=%d %d %d\n",n,M[n],s[n]);} if(n<=20000&&delta3(n)!=s[n]){if(!b2++)printf("delta3!=sigma n=%d\n",n);} }
 printf("N=%d ecarts DP/sigma=%d ; delta3/sigma(n<=min(N,20000))=%d\n",N,b1,b2);
 printf("edges max:"); for(int n=1;n<=40;n++)printf(" %d",3*n-s[n]); puts("");
 printf("P3:"); for(int n=4;n<=64;n+=2){int a=round(cbrt(n-1));int e=(a>=3&&a%2&&a*a*a+1==n);printf(" %d:%d",n,2*n-s[n]-e);}puts("");}
