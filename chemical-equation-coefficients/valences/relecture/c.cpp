// faster independent search: for every nonsingular k-subset M of species with |det M| > best, order of v in Z^k/M = det/gcd(det, adj(M) v)
#include <bits/stdc++.h>
using namespace std; typedef long long ll; typedef vector<int> V; int k;
bool ok(const V&c,const V&w){ll W=0,N=0,m=0;for(int i=0;i<k;i++)if(c[i]){W+=(ll)w[i]*c[i];N+=c[i];m=max<ll>(m,w[i]);}return N>=2&&!(W&1)&&W>=2*(N-1)&&2*m<=W;}
void gen(int s,const V&w,V&c,int i,int left,vector<V>&S){if(i==k){if(ok(c,w))S.push_back(c);return;}for(int x=0;x<=left;x++){c[i]=x;gen(s,w,c,i+1,left-x,S);}c[i]=0;}
// fraction-free Gauss-Jordan on [M|I] -> det, adj
ll adj(const int*id,const vector<V>&S,ll A[5][5]){ll a[5][10];for(int r=0;r<k;r++)for(int c=0;c<k;c++){a[r][c]=S[id[c]][r];a[r][k+c]=r==c;}ll p=1;
 for(int i=0;i<k;i++){int q=i;while(q<k&&!a[q][i])q++;if(q==k)return 0;if(q!=i){for(int c=0;c<2*k;c++)swap(a[q][c],a[i][c]);for(int c=0;c<2*k;c++)a[i][c]=-a[i][c];}
  for(int r=0;r<k;r++)if(r!=i){ll f=a[r][i];for(int c=0;c<2*k;c++)a[r][c]=(a[r][c]*a[i][i]-f*a[i][c])/p;}p=a[i][i];
  for(int r=0;r<i;r++)a[r][r]=p;}
 for(int r=0;r<k;r++)for(int c=0;c<k;c++)A[r][c]=a[r][k+c];return p;}
ll solve(const vector<V>&S,V*am=nullptr){int n=S.size();ll best=n?1:0;
 // rank<k covered: any circuit extends to a k+1-subset of full rank because X_2-type species span
 #pragma omp parallel for schedule(dynamic)
 for(int f=0;f<n;f++){int id[5];id[0]=f;for(int j=1;j<k;j++)id[j]=f+j;if(id[k-1]>=n)continue;
  while(1){ll A[5][5];ll d=llabs(adj(id,S,A));ll b;
   #pragma omp atomic read
   b=best;
   if(d>b)for(int v=0;v<n;v++){ll g=d;for(int r=0;r<k&&g>1;r++){ll t=0;for(int c=0;c<k;c++)t+=A[r][c]*S[v][c];g=__gcd(g,llabs(t));}if(d/g>b){b=d/g;
     #pragma omp critical
     if(b>best){best=b;if(am){am->clear();for(int j=0;j<k;j++)am->push_back(id[j]);am->push_back(v);}}}}
   int p=k-1;while(p>=1&&id[p]==n-k+p)p--;if(p<1)break;id[p]++;for(int j=p+1;j<k;j++)id[j]=id[j-1]+1;}}
 return best;}
int main(int ac,char**av){string line;while(getline(cin,line)){stringstream ss(line);int s;ss>>s;V w;int x;while(ss>>x)w.push_back(x);k=w.size();vector<V>S;V c(k,0);gen(s,w,c,0,s,S);V am;ll h=solve(S,&am);ll full=s;for(int i=1;i<k;i++)full*=s-1;
 int odd=0,w0=0;V ev;for(int x:w)if(x&1){odd++;w0=x;}else ev.push_back(x);sort(ev.rbegin(),ev.rend());
 ll sp=s&~1,e=sp;for(int i=1;i<k;i++)e*=sp-1;string st;
 if(!odd)st=h==full?"T1.1 ok":"T1.1 FAIL";else if(2*h>full)st="UPPER FAIL";else if(odd==k&&s>=4)st=2*h==e?"T1.4 ok":"T1.4 FAIL";
 else if(odd==1&&k>=2){bool hyp=s%2==0||ev[0]<=(s-1)*w0;bool hyp2=hyp||s==3||ev.size()==1||ev[1]<=(s-1)*w0;st=string(2*h==full?"reached":"not")+(hyp?" hyp":" nohyp")+(hyp2?" hyp2":"");if((hyp||hyp2)&&2*h!=full)st+=" FAIL";}
 else st=2*h==full?"mixed reached":"mixed below";
 printf("s=%d w=",s);for(int x:w)printf("%d ",x);printf("n=%zu H=%lld bound=%g %s  [",S.size(),h,odd?full/2.:full*1.,st.c_str());for(size_t i=0;i<am.size();i++){for(int x:S[am[i]])printf("%d",x);printf(i+1<am.size()?" ":"");}puts("]");fflush(stdout);}}
