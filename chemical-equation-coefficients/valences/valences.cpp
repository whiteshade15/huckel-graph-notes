// Exhaustive search from the definition. Usage: ./valences s w1 w2 ... wk
// Species: compositions (n_1..n_k), 2 <= sum n_i <= s, realised by a connected loopless multigraph in which
// every atom of element i has degree w_i.  Criterion (Senior): W=sum w_i n_i even, W >= 2(N-1), 2*max w <= W.
// Prints the largest coefficient of a uniquely balanced equation (all (k+1)-subsets; isomer pairs give 1).
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <numeric>
#include <array>
using namespace std; typedef long long ll; typedef array<int,6> C;
int k,s,w[6]; vector<C> cols;
ll det(ll a[6][6],int n){ll prev=1,sg=1;for(int i=0;i<n-1;i++){if(!a[i][i]){int p=i+1;while(p<n&&!a[p][i])p++;if(p==n)return 0;for(int c=0;c<n;c++)swap(a[i][c],a[p][c]);sg=-sg;}
 for(int r=i+1;r<n;r++)for(int c=i+1;c<n;c++)a[r][c]=(a[r][c]*a[i][i]-a[r][i]*a[i][c])/prev;prev=a[i][i];}return sg*a[n-1][n-1];}
void gen(C c,int i,int left){if(i==k){int N=s-left,W=0,mx=0;for(int j=0;j<k;j++){W+=w[j]*c[j];if(c[j])mx=max(mx,w[j]);}
  if(N>=2&&W%2==0&&W>=2*(N-1)&&2*mx<=W)cols.push_back(c);return;}for(int x=0;x<=left;x++){c[i]=x;gen(c,i+1,left-x);}}
int main(int ac,char**av){s=atoi(av[1]);k=ac-2;for(int i=0;i<k;i++)w[i]=atoi(av[i+2]);gen(C{},0,s);int n=cols.size();ll best=n?1:0;vector<int> arg;
#pragma omp parallel for schedule(dynamic)
 for(int f=0;f<=n-k-1;f++){vector<int> id(k+1),la;for(int i=0;i<=k;i++)id[i]=f+i;ll lb=1;
  while(true){ll g=0,m=0;for(int o=0;o<=k;o++){ll a[6][6];int q=0;for(int j=0;j<=k;j++)if(j!=o){for(int r=0;r<k;r++)a[r][q]=cols[id[j]][r];q++;}ll d=llabs(det(a,k));g=gcd(g,d);m=max(m,d);}
   if(g&&m/g>lb){lb=m/g;la=id;}
   int p=k;while(p>=1&&id[p]==n-1-(k-p))p--;if(p<1)break;id[p]++;for(int j=p+1;j<=k;j++)id[j]=id[j-1]+1;}
  #pragma omp critical
  if(lb>best){best=lb;arg=la;}}
 ll t=s;for(int i=1;i<k;i++)t*=s-1;printf("s=%d w=",s);for(int i=0;i<k;i++)printf("%d ",w[i]);printf("species=%d max=%lld  s(s-1)^(k-1)=%lld :",n,best,t);
 for(int i:arg){printf(" (");for(int r=0;r<k;r++)printf("%d%s",cols[i][r],r<k-1?",":")");}puts("");}
