/* Exhaustif : toutes les matrices entieres [0,m]^{k x k}, positions (i,i) i<k dans [1,m-1], |det|>F, atteintes par pas unitaires depuis les sommets
   (det est affine en chaque entree : une direction ne fait pas baisser |det|). Donne max |det|/gcd. usage ./region k m F */
#include <bits/stdc++.h>
using namespace std;typedef long long L;typedef array<signed char,25> K;
static L det(int n,const L*a){if(n==1)return a[0];if(n==2)return a[0]*a[3]-a[1]*a[2];if(n==3)return a[0]*(a[4]*a[8]-a[5]*a[7])-a[1]*(a[3]*a[8]-a[5]*a[6])+a[2]*(a[3]*a[7]-a[4]*a[6]);
 L r=0,m[16];for(int j=0;j<n;j++){if(!a[j])continue;int q=0;for(int i=1;i<n;i++)for(int l=0;l<n;l++)if(l!=j)m[q++]=a[i*n+l];L d=a[j]*det(n-1,m);r+=j&1?-d:d;}return r;}
struct H{size_t operator()(const K&k)const{size_t h=1469598103934665603ULL;for(auto c:k)h=(h^(unsigned char)c)*1099511628211ULL;return h;}};
int main(int c,char**v){int k=atoi(v[1]);L m=atoi(v[2]),F=atoll(v[3]);unordered_set<K,H>S;vector<K>Q;L best=0;K bm{};
 auto D=[&](const K&x){L a[25];for(int i=0;i<k*k;i++)a[i]=x[i];return llabs(det(k,a));};auto diag=[&](int i){return i/k==i%k&&i/k<k-1;};
 for(unsigned long s=0;s<1UL<<(k*k);s++){K x{};for(int i=0;i<k*k;i++){int b=s>>i&1;x[i]=diag(i)?(b?m-1:1):(b?m:0);}if(D(x)>F&&S.insert(x).second)Q.push_back(x);}
 size_t n0=Q.size();for(size_t h=0;h<Q.size();h++){K x=Q[h];L a[25],b[16];for(int i=0;i<k*k;i++)a[i]=x[i];L g=0;for(int r=0;r<k&&g!=1;r++)for(int l=0;l<k;l++){int q=0;for(int i=0;i<k;i++)if(i!=r)for(int j=0;j<k;j++)if(j!=l)b[q++]=a[i*k+j];g=__gcd(g,llabs(det(k-1,b)));}
  L e=D(x)/g;if(e>best){best=e;bm=x;}
  for(int i=0;i<k*k;i++)for(int s=-1;s<=1;s+=2){K y=x;y[i]+=s;L lo=diag(i)?1:0,hi=diag(i)?m-1:m;if(y[i]<lo||y[i]>hi)continue;if(D(y)>F&&S.insert(y).second)Q.push_back(y);}
  if(Q.size()>30000000){puts("trop grand");return 1;}}
 printf("k=%d m=%lld sommets>F %zu, matrices |det|>%lld : %zu, max det/gcd = %lld :",k,m,n0,F,Q.size(),best);for(int i=0;i<k*k;i++)printf("%s%d",i%k?",":" | ",bm[i]);puts("");}
