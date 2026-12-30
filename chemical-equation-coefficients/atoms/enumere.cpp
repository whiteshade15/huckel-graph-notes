// Exhaustive check from the definition. Usage: ./enumere k s
// All (k+1)-subsets of nonzero columns of N^k with sum <= s; coefficients = maximal minors / gcd.
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <numeric>
#include <array>
using namespace std; typedef long long ll; typedef array<int,6> C;
int k,s; vector<C> cols;
ll det(vector<vector<ll>> a){int n=a.size();ll prev=1,sg=1;for(int i=0;i<n-1;i++){if(!a[i][i]){int p=i+1;while(p<n&&!a[p][i])p++;if(p==n)return 0;swap(a[i],a[p]);sg=-sg;}
 for(int r=i+1;r<n;r++)for(int c=i+1;c<n;c++)a[r][c]=(a[r][c]*a[i][i]-a[r][i]*a[i][c])/prev;prev=a[i][i];}return sg*a[n-1][n-1];}
void gen(C c,int i,int left){if(i==k){if(left<s)cols.push_back(c);return;}for(int x=0;x<=left;x++){c[i]=x;gen(c,i+1,left-x);}}
int main(int ac,char**av){k=atoi(av[1]);s=atoi(av[2]);gen(C{},0,s);int n=cols.size();ll best=0,cnt=0;vector<int> arg;
#pragma omp parallel for schedule(dynamic)
 for(int f=0;f<=n-k-1;f++){vector<int> id(k+1);id[0]=f;for(int i=1;i<=k;i++)id[i]=f+i;ll lb=0,lc=0;vector<int> la;
  while(true){lc++;ll g=0,m=0;for(int o=0;o<=k;o++){vector<vector<ll>> a(k,vector<ll>(k));int q=0;for(int j=0;j<=k;j++)if(j!=o){for(int r=0;r<k;r++)a[r][q]=cols[id[j]][r];q++;}ll d=llabs(det(a));g=gcd(g,d);m=max(m,d);}
   if(g&&m/g>lb){lb=m/g;la=id;}
   int p=k;while(p>=1&&id[p]==n-1-(k-p))p--;if(p<1)break;id[p]++;for(int j=p+1;j<=k;j++)id[j]=id[j-1]+1;}
  #pragma omp critical
  {cnt+=lc;if(lb>best){best=lb;arg=la;}}}
 ll t=s;for(int i=1;i<k;i++)t*=s-1;printf("k=%d s=%d subsets=%lld max=%lld formula=%lld %s :",k,s,cnt,best,t,best==t?"OK":"DIFFERENT");
 for(int i:arg){printf(" (");for(int r=0;r<k;r++)printf("%d%s",cols[i][r],r<k-1?",":")");}puts("");}
