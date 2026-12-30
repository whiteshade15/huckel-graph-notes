// chemins auto-evitants du nid d'abeilles (sites=(x,y,d)), DFS brut ; anneaux par fermeture
#include <bits/stdc++.h>
#include <thread>
using namespace std;const int L=100;
static int nb[L*L*2][3];
static void init(){for(int y=1;y<L-1;y++)for(int x=1;x<L-1;x++){int u=2*(y*L+x),d=u+1;nb[u][0]=d;nb[u][1]=d-2;nb[u][2]=d-2*L;nb[d][0]=u;nb[d][1]=u+2;nb[d][2]=u+2*L;}}
struct T{vector<char>o;long c[64]={},r[64]={};int W[64],Pm[64];int N,NR;int dist0[L*L*2];int s0;bool rings;
 T():o(L*L*2,0){memset(W,-1,sizeof W);memset(Pm,-1,sizeof Pm);}
 void ch(int p,int n,int ct){c[n]++;if(ct>W[n])W[n]=ct;if(n==N)return;for(int k=0;k<3;k++){int q=nb[p][k];if(o[q])continue;int t=0;for(int j=0;j<3;j++)t+=o[nb[q][j]];o[q]=1;ch(q,n+1,ct+t-1);o[q]=0;}}
 void ri(int p,int n,int ct){ // racine = site minimal ; ct contacts comptes en aretes induites hors chemin
  for(int k=0;k<3;k++){int q=nb[p][k];if(q==s0&&n>=6){r[n]++;int v=ct-1;if(v>Pm[n])Pm[n]=v;}}
  if(n==NR)return;for(int k=0;k<3;k++){int q=nb[p][k];if(o[q]||q<s0||dist0[q]>NR-n)continue;int t=0;for(int j=0;j<3;j++)t+=o[nb[q][j]];o[q]=1;ri(q,n+1,ct+t-1);o[q]=0;}}
};
int pN(int N){int p=0;while((long)p*p<6L*N||(p-N)%2)p++;return p;}
int main(int a,char**v){init();int N=atoi(v[1]),NR=atoi(v[2]);
 // prefixes de profondeur 12
 vector<vector<int>>pre;vector<char>o(L*L*2,0);vector<int>cur{2*(50*L+50)};int D=min(12,N);
 function<void()>go=[&]{if((int)cur.size()==D){pre.push_back(cur);return;}for(int k=0;k<3;k++){if(cur.size()==1&&k)break;int q=nb[cur.back()][k];if(find(cur.begin(),cur.end(),q)!=cur.end())continue;cur.push_back(q);go();cur.pop_back();}};go();
 atomic<int>ix{0};vector<T*>ts;vector<thread>th;for(int i=0;i<4;i++){ts.push_back(new T);T*t=ts.back();t->N=N;t->NR=NR;th.emplace_back([&,t]{int i;while((i=ix++)<(int)pre.size()){auto&p=pre[i];int ct=0;for(size_t m=0;m<p.size();m++){if(m){int z=0;for(int j=0;j<3;j++)z+=t->o[nb[p[m]][j]];ct+=z-1;}t->o[p[m]]=1;}t->ch(p.back(),p.size(),ct);for(int q:p)t->o[q]=0;}});}
 for(auto&t:th)t.join();
 bool ok=true;for(int n=D;n<=N;n++){long c=0;int W=-1;for(auto t:ts)c+=t->c[n],W=max(W,t->W[n]);int f=(n-pN(n))/2+1;if(W!=f)ok=false;printf("n=%d chemins(1er pas fixe) %ld W=%d formule %d %s\n",n,c,W,f,W==f?"":"ECART");}
 {T t;t.N=11;int s=2*(50*L+50);t.o[s]=1;t.ch(s,1,0);for(int n=1;n<=11;n++)printf("n=%d chemins %ld W=%d formule %d %s\n",n,t.c[n],t.W[n],(n-pN(n))/2+1,t.W[n]==(n-pN(n))/2+1?"":"ECART");}
 fflush(stdout);
 // anneaux : 2 types de racine
 int PM[64];long RC[64]={};memset(PM,-1,sizeof PM);
 for(int d=0;d<2;d++){int s=2*(50*L+50)+d;vector<int>ds(L*L*2,999);deque<int>q{s};ds[s]=0;while(q.size()){int p=q.front();q.pop_front();if(ds[p]>40)continue;for(int k=0;k<3;k++)if(nb[p][k]>=s&&ds[nb[p][k]]==999)ds[nb[p][k]]=ds[p]+1,q.push_back(nb[p][k]);}
  // prefixes prof 10
  vector<vector<int>>pr;cur={s};function<void()>g2=[&]{if(cur.size()==5){pr.push_back(cur);return;}for(int k=0;k<3;k++){int q=nb[cur.back()][k];if(q<s||find(cur.begin(),cur.end(),q)!=cur.end())continue;cur.push_back(q);g2();cur.pop_back();}};g2();
  ix=0;th.clear();vector<T*>t2;for(int i=0;i<4;i++){T*t=new T;t2.push_back(t);t->NR=NR;t->s0=s;copy(ds.begin(),ds.end(),t->dist0);th.emplace_back([&,t]{int i;while((i=ix++)<(int)pr.size()){auto&p=pr[i];for(int q:p)t->o[q]=1;t->ri(p.back(),p.size(),0);for(int q:p)t->o[q]=0;}});}
  for(auto&t:th)t.join();for(int n=6;n<=NR;n++)for(auto t:t2){RC[n]+=t->r[n];PM[n]=max(PM[n],t->Pm[n]);}}
 for(int n=6;n<=NR;n+=2){int f=-1;if(n%4==2){int h=n/4;int q=1;while(q*(q-1)<6*h)q++;f=2*h+1-q;}else if(n>=12){int h=n/4;f=(4*h-3-pN(4*h+1))/2;for(int k=2;k<20;k++)if(n==6*k*(k+1))f--;}
  if(PM[n]!=f)ok=false;printf("n=%d anneaux %ld P=%d formule %d %s\n",n,RC[n]/2,PM[n],f,PM[n]==f?"":"ECART");}
 puts(ok?"ACCORD":"DESACCORD");}
