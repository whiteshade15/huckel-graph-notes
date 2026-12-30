/* Pour chaque sommet (positions (i,i), i<k, dans {1,m-1}, autres dans {0,m}), |det| est un polynome en m de degre <=k.
   (1) U_k(m)-(+-det) a toutes ses differences finies >=0 en m=2 : donc |det|<=U_k(m) pour tout entier m>=2.
   (2) k=4 (m>=5) et k=5 (m>=3) : liste les sommets ou |det|>F_k(m) ; verifie que tout voisin par pas unitaire permis a |det|<=F_k (differences finies),
       que hors de la liste |det|<=F_k, et que le pgcd des mineurs k-1 est multiple de 3 (k=4, m=2 mod 3) ou de 2 (k=5, m impair).
   usage ./majorant k */
#include <stdio.h>
#include <stdlib.h>
typedef long long L;static int k;
static L det(int n,const L*a){if(n==1)return a[0];if(n==2)return a[0]*a[3]-a[1]*a[2];if(n==3)return a[0]*(a[4]*a[8]-a[5]*a[7])-a[1]*(a[3]*a[8]-a[5]*a[6])+a[2]*(a[3]*a[7]-a[4]*a[6]);
 L r=0,m[16];for(int j=0;j<n;j++){if(!a[j])continue;int q=0;for(int i=1;i<n;i++)for(int l=0;l<n;l++)if(l!=j)m[q++]=a[i*n+l];L d=a[j]*det(n-1,m);r+=j&1?-d:d;}return r;}
static L gcdl(L a,L b){a=llabs(a);b=llabs(b);while(b){L t=a%b;a=b;b=t;}return a;}
static L U(L m){return k==2?m*m:k==3?2*m*m*m-2*m*m+m:k==4?3*m*m*m*m-3*m*m*m+3*m*m:5*m*m*m*m*m-4*m*m*m*m+6*m*m*m-4*m*m+m;}
static L F(L m){return k==4?U(m)-m*(m+1):U(m)-m*m*(m-2);}
static int diag(int i){return i/k==i%k&&i/k<k-1;}
static void mat(unsigned long s,L m,L*A){for(int i=0;i<k*k;i++){int b=s>>i&1;A[i]=diag(i)?(b?m-1:1):(b?m:0);}}
/* vrai si G(m)-|det|>=0 pour tout m>=m0 */
static int dom(unsigned long s,int pos,int st,L(*G)(L),int m0){for(int sg=-1;sg<=1;sg+=2){L e[7],A[25];for(int t=0;t<=k;t++){mat(s,m0+t,A);if(pos>=0)A[pos]+=st;e[t]=G(m0+t)-sg*det(k,A);}
  for(int o=0;o<=k;o++){if(e[0]<0)return 0;for(int t=0;t<k-o;t++)e[t]=e[t+1]-e[t];}}return 1;}
int main(int c,char**v){k=atoi(v[1]);unsigned long N=1UL<<(k*k);L fail=0,mx[3]={0};
 #pragma omp parallel for reduction(+:fail) reduction(max:mx[:3])
 for(unsigned long s=0;s<N;s++){fail+=!dom(s,-1,0,U,2);for(int t=0;t<3;t++){L A[25];mat(s,t+2,A);L d=llabs(det(k,A));if(d>mx[t])mx[t]=d;}}
 printf("k=%d sommets %lu : non majores par U %lld ; max en m=2,3,4 : %lld %lld %lld (U=%lld %lld %lld)\n",k,N,fail,mx[0],mx[1],mx[2],U(2),U(3),U(4));
 if(k>=4){int m0=k==4?5:3,p=k==4?3:2;L ex=0,badn=0,badg=0,amb=0;
  #pragma omp parallel for reduction(+:ex,badn,badg,amb)
  for(unsigned long s=0;s<N;s++)if(!dom(s,-1,0,F,m0)){ex++;L A[25];/* vraiment > F partout ? */for(int t=0;t<=k;t++){mat(s,m0+t,A);if(llabs(det(k,A))<=F(m0+t)){amb++;break;}}
    for(int i=0;i<k*k;i++){int b=s>>i&1;if(!dom(s,i,b?-1:1,F,m0))badn++;}
    mat(s,m0,A);L g=0,b[16];for(int r=0;r<k;r++)for(int l=0;l<k;l++){int q=0;for(int i=0;i<k;i++)if(i!=r)for(int j=0;j<k;j++)if(j!=l)b[q++]=A[i*k+j];g=gcdl(g,det(k-1,b));}if(g%p)badg++;}
  printf("  sommets depassant F (m>=%d) : %lld ; ambigus %lld ; voisins depassant F : %lld ; pgcd non multiple de %d (m=%d) : %lld\n",m0,ex,amb,badn,p,m0,badg);}
}
