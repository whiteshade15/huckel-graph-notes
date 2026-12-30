// Second programme independant de benz.c (C++) : controle2 HMAX
// Methode differente : formes libres par ajout d'une cellule + forme canonique (12 symetries) dans une table de hachage ;
// trous par remplissage du complementaire ; sommets = triangles de cellules ;
// Kekule par determinant de la matrice de biadjacence modulo p (pour un benzenoide |det| = nombre de structures de Kekule,
// Dewar et Longuet-Higgins 1952 ; ici on n'utilise que : det != 0 mod p => couplage parfait, et on compare a benz.c).
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <vector>
#include <unordered_set>
#include <algorithm>
#include <map>
typedef unsigned __int128 u128;
struct H{size_t operator()(u128 x)const{unsigned long long a=(unsigned long long)x,b=(unsigned long long)(x>>64);a^=b*0x9E3779B97F4A7C15ULL;a^=a>>29;a*=0xBF58476D1CE4E5B9ULL;a^=a>>32;return a;}};
static const int DQ[6]={1,1,0,-1,-1,0},DR[6]={0,-1,-1,0,1,1};
static const long long P=1000000007LL;
static int HMAX;
static u128 canon(int n,const int*q,const int*r){
  u128 best=0;bool first=true;int a[20],b[20];
  for(int refl=0;refl<2;refl++){
    for(int i=0;i<n;i++){a[i]=refl?r[i]:q[i];b[i]=refl?q[i]:r[i];}
    for(int rot=0;rot<6;rot++){
      int mq=1000,mr=1000;
      for(int i=0;i<n;i++){int t=a[i];a[i]=-b[i];b[i]=t+b[i];if(a[i]<mq)mq=a[i];if(b[i]<mr)mr=b[i];}
      for(int i=0;i<n;i++){int x=a[i]-mq,y=b[i]-mr; if(x>15||y>15||n>16){fprintf(stderr,"debordement\n");exit(1);}}
      // 8 bits par cellule (x,y <= 15), donc n <= 16
      unsigned short w[20];for(int i=0;i<n;i++)w[i]=(unsigned short)((a[i]-mq)*16+(b[i]-mr));
      std::sort(w,w+n);u128 c=0;for(int i=0;i<n;i++)c=(c<<8)|w[i];
      if(first||c<best){best=c;first=false;}
    }
  }
  return best;
}
static void decode(u128 c,int n,int*q,int*r){for(int i=n-1;i>=0;i--){int w=(int)(c&255);c>>=8;q[i]=w/16;r[i]=w%16;}}
static long long pw(long long a,long long e){long long x=1;a%=P;while(e){if(e&1)x=x*a%P;a=a*a%P;e>>=1;}return x;}
int main(int argc,char**argv){
  HMAX=atoi(argv[1]);
  std::vector<u128> level;{int q=0,r=0;level.push_back(canon(1,&q,&r));}
  static unsigned char g[64][64],seen[64][64];static int vid[64][64][2];
  for(int h=1;h<=HMAX;h++){
    std::map<int,long long> tot,kek;long long nh=0;
    for(u128 c:level){
      int q[20],r[20];decode(c,h,q,r);
      memset(g,0,sizeof g);memset(seen,0,sizeof seen);
      int mxq=0,mxr=0;
      for(int i=0;i<h;i++){q[i]+=3;r[i]+=3;g[q[i]][r[i]]=1;if(q[i]>mxq)mxq=q[i];if(r[i]>mxr)mxr=r[i];}
      // remplissage du complementaire dans la boite [1..mxq+2]x[1..mxr+2]
      int Q1=mxq+2,R1=mxr+2;std::vector<int> st;st.push_back(1*64+1);seen[1][1]=1;long long cnt=1;
      while(!st.empty()){int v=st.back();st.pop_back();int a=v/64,b=v%64;
        for(int k=0;k<6;k++){int x=a+DQ[k],y=b+DR[k];if(x<1||x>Q1||y<1||y>R1||g[x][y]||seen[x][y])continue;seen[x][y]=1;cnt++;st.push_back(x*64+y);}}
      if((long long)Q1*R1-h-cnt>0){nh++;continue;}
      // sommets : triangle "haut" (c, c+D0, c+D1)->type 0 ancre en c ; triangle "bas" (c, c+D0, c+D5) -> type 1 ancre en c
      // type 0 ancre (a,b) : cellules (a,b),(a+1,b),(a+1,b-1) ; type 1 ancre (a,b) : cellules (a,b),(a+1,b),(a,b+1)
      int nv[2]={0,0},ni=0;std::vector<int> va[2],vb[2];
      for(int a=1;a<=Q1;a++)for(int b=1;b<=R1+1;b++){
        int s0=g[a][b]+g[a+1][b]+g[a+1][b-1];vid[a][b][0]=-1;
        if(s0){vid[a][b][0]=nv[0]++;va[0].push_back(a);vb[0].push_back(b);if(s0==3)ni++;}
        int s1=g[a][b]+g[a+1][b]+g[a][b+1];vid[a][b][1]=-1;
        if(s1){vid[a][b][1]=nv[1]++;va[1].push_back(a);vb[1].push_back(b);if(s1==3)ni++;}
      }
      tot[ni]++;
      if(nv[0]!=nv[1])continue;
      int n=nv[0];static long long M[80][80];
      for(int i=0;i<n;i++)for(int j=0;j<n;j++)M[i][j]=0;
      for(int i=0;i<n;i++){int a=va[0][i],b=vb[0][i];
        // type0(a,b) = {(a,b),(a+1,b),(a+1,b-1)} ; voisins (partagent 2 cellules) :
        // par {(a,b),(a+1,b)} : type1(a,b) ; par {(a+1,b),(a+1,b-1)} : type1(a+1,b-1) ; par {(a,b),(a+1,b-1)} : type1(a,b-1)
        if(g[a][b]||g[a+1][b]) M[i][vid[a][b][1]]=1;
        if(g[a+1][b]||g[a+1][b-1]) M[i][vid[a+1][b-1][1]]=1;
        if(g[a][b]||g[a+1][b-1]) M[i][vid[a][b-1][1]]=1;
      }
      bool sing=false;
      for(int c2=0;c2<n&&!sing;c2++){int p=-1;for(int i=c2;i<n;i++)if(M[i][c2]){p=i;break;}
        if(p<0){sing=true;break;}
        if(p!=c2)for(int j=0;j<n;j++)std::swap(M[p][j],M[c2][j]);
        long long inv=pw(M[c2][c2],P-2);
        for(int i=c2+1;i<n;i++)if(M[i][c2]){long long f=M[i][c2]*inv%P;for(int j=c2;j<n;j++)M[i][j]=((M[i][j]-f*M[c2][j])%P+P)%P;}
      }
      if(!sing)kek[ni]++;
    }
    printf("h %d libres %zu sanstrou %lld |",h,level.size(),(long long)level.size()-nh);
    for(auto&kv:tot)printf(" %d:(%lld,%lld)",kv.first,kv.second,kek[kv.first]);
    printf("\n");fflush(stdout);
    if(h==HMAX)break;
    std::unordered_set<u128,H> nxt;nxt.reserve(level.size()*6);
    for(u128 c:level){int q[20],r[20];decode(c,h,q,r);
      for(int i=0;i<h;i++)for(int k=0;k<6;k++){int x=q[i]+DQ[k],y=r[i]+DR[k];bool in=false;
        for(int j=0;j<h;j++)if(q[j]==x&&r[j]==y){in=true;break;}
        if(in)continue;q[h]=x;r[h]=y;nxt.insert(canon(h+1,q,r));}}
    level.assign(nxt.begin(),nxt.end());
  }
}
