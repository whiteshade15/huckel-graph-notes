/* Majorant et realisation de f_k(m), k<=5. Positions (i,i), i<k, dans {1,m-1} ; autres entrees dans {0,m}.
   U = max |det| ; F = max |det|/gcd(mineurs k-1) sur ces sommets. usage ./sommets k m1 m2 */
#include <stdio.h>
#include <stdlib.h>
typedef long long L; static L gcdl(L a,L b){if(a<0)a=-a;if(b<0)b=-b;while(b){L t=a%b;a=b;b=t;}return a;}
static L det(int n,L*a,int st){ if(n==1)return a[0]; if(n==2)return a[0]*a[st+1]-a[1]*a[st];
 if(n==3){L*b=a+st,*c=b+st;return a[0]*(b[1]*c[2]-b[2]*c[1])-a[1]*(b[0]*c[2]-b[2]*c[0])+a[2]*(b[0]*c[1]-b[1]*c[0]);}
 L r=0;L m[25];for(int j=0;j<n;j++){if(!a[j])continue;for(int i=1;i<n;i++){int q=0;for(int l=0;l<n;l++)if(l!=j)m[(i-1)*(n-1)+q++]=a[i*st+l];}L d=a[j]*det(n-1,m,n-1);r+=j&1?-d:d;}return r;}
static L gm(int n,L*a){L g=0,m[25];for(int r=0;r<n;r++)for(int c=0;c<n;c++){int q=0;for(int i=0;i<n;i++)if(i!=r)for(int j=0;j<n;j++)if(j!=c)m[q++]=a[i*n+j];g=gcdl(g,det(n-1,m,n-1));if(g==1)return 1;}return g;}
int main(int c,char**v){int k=atoi(v[1]);for(L m=atoi(v[2]);m<=atoi(v[3]);m++){L U=0,F=0,A[25],B[25];
 for(unsigned long s=0;s<1UL<<(k*k);s++){for(int i=0;i<k*k;i++){int b=s>>i&1;int r=i/k,q=i%k;A[i]=(r==q&&r<k-1)?(b?m-1:1):(b?m:0);}
  L d=det(k,A,k);if(d<0)d=-d;if(d>U)U=d;if(d>F){L g=gm(k,A);if(d/g>F){F=d/g;for(int i=0;i<k*k;i++)B[i]=A[i];}}}
 printf("k=%d m=%lld majorant=%lld atteint=%lld  ",k,m,U,F);for(int i=0;i<k*k;i++)printf("%lld%s",B[i],i%k==k-1?" | ":",");puts("");fflush(stdout);}}
