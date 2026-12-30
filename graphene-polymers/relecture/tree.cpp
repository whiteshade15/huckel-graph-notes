// teste par definition toutes les relations de 5(a)-(e)
#include <bits/stdc++.h>
using namespace std; typedef vector<char> B; typedef pair<int,int> P;
const int DX[6]={1,0,-1,-1,0,1},DY[6]={0,1,1,0,-1,-1};
map<string,long> fails; long nsteps=0,ntrees=0,npocket=0,eqE=0; int maxk=0,maxh=0; long minslack4=1e9,minslackE=1e9,minslack3=1e9; map<int,long> depth; long cGgt1=0,fgt1=0,Mgt1=0;
void F(const char*s){fails[s]++;}
#define CK(c,s) if(!(c))F(s)
struct Grid{int L; int id(int x,int y){return y*L+x;}};
int L;
inline int I(int x,int y){return y*L+x;}
// triangles: 2*id = up (x,y),(x+1,y),(x,y+1) ; 2*id+1 = down (x+1,y),(x,y+1),(x+1,y+1)
inline void verts(int t,int*v){int p=t>>1; if(t&1){v[0]=p+1;v[1]=p+L;v[2]=p+L+1;}else{v[0]=p;v[1]=p+1;v[2]=p+L;}}
inline void nbt(int t,int*w){int p=t>>1; if(t&1){w[0]=2*p;w[1]=2*(p+1);w[2]=2*(p+L);}else{w[0]=2*p+1;w[1]=2*(p-1)+1;w[2]=2*(p-L)+1;}}
int dl[6];
// triangles autour du point p
inline void around(int p,int*t){t[0]=2*p;t[1]=2*(p-1);t[2]=2*(p-L);t[3]=2*(p-1)+1;t[4]=2*(p-L)+1;t[5]=2*(p-L-1)+1;}
struct UF{vector<int>p;UF(int n):p(n){iota(p.begin(),p.end(),0);}int f(int x){while(p[x]!=x)x=p[x]=p[p[x]];return x;}bool u(int a,int b){a=f(a);b=f(b);if(a==b)return false;p[a]=b;return true;}};
bool okpt(int x,int y){return x>=1&&y>=1&&x<L-1&&y<L-1;}
B sset(const B&V){B S(2*L*L,0);for(int y=1;y<L-1;y++)for(int x=1;x<L-1;x++)if(V[I(x,y)]){int t[6];around(I(x,y),t);for(int k=0;k<6;k++)S[t[k]]=1;}return S;}
// domaine : triangles de la parallele [1,L-2]^2
bool tdom(int t){int v[3];verts(t,v);for(int k=0;k<3;k++){int x=v[k]%L,y=v[k]/L;if(x<1||y<1||x>L-2||y>L-2)return false;}return true;}
int pockets(const B&S){ // triangles hors S non relies (par sommet) a l'infini
  B seen(L*L,0);vector<int>st; int s=I(1,1);seen[s]=1;st.push_back(s);
  while(st.size()){int p=st.back();st.pop_back();int t[6];around(p,t);for(int k=0;k<6;k++)if((t[k]>>1)>=0&&tdom(t[k])&&!S[t[k]]){int v[3];verts(t[k],v);for(int j=0;j<3;j++)if(!seen[v[j]]){seen[v[j]]=1;st.push_back(v[j]);}}}
  int c=0;for(int y=1;y<L-2;y++)for(int x=1;x<L-2;x++)for(int d=0;d<2;d++){int t=2*I(x,y)+d;if(!S[t]){int v[3];verts(t,v);if(!seen[v[0]])c++;}}return c;}
int perim(const B&S){int c=0;for(int y=1;y<L-1;y++)for(int x=1;x<L-1;x++)for(int d=0;d<2;d++){int t=2*I(x,y)+d;if(S[t]){int w[3];nbt(t,w);for(int k=0;k<3;k++)c+=!S[w[k]];}}return c;}
void run(const vector<P>&A0){
 {set<P> q(A0.begin(),A0.end());int e2=0;for(auto&a:q)for(int j=0;j<6;j++)e2+=q.count({a.first+DX[j],a.second+DY[j]});if(q.size()!=A0.size()||e2!=2*(int)q.size()-2){F("GENERATEUR pas un arbre");return;}}
  int x0=1e9,y0=1e9,x1=-1e9,y1=-1e9;for(auto&a:A0){x0=min(x0,a.first);x1=max(x1,a.first);y0=min(y0,a.second);y1=max(y1,a.second);}
  L=max(x1-x0,y1-y0)+8;for(int k=0;k<6;k++)dl[k]=DX[k]+L*DY[k];
  B V(L*L,0);for(auto&a:A0)V[I(a.first-x0+4,a.second-y0+4)]=1;
  B S=sset(V); if(pockets(S)){npocket++; int q2=perim(S);long q=q2/2;CK(6*(long)A0.size()<=q*(q-1),"6h<=q(q-1) avec poche");return;}
  ntrees++;maxh=max(maxh,(int)A0.size());
  vector<B> W{V};int k=0;long prevq=-1;
  while(1){
    B&V=W[k];B S=sset(V);
    int h=0;for(char c:V)h+=c; if(!h)break; nsteps++;
    int per=perim(S);CK(per%2==0,"perimetre pair");long q=per/2;
    CK(pockets(S)==0,"(c) poche");
    B Vp(L*L,0),D(L*L,0),inter(L*L,0);
    for(int y=1;y<L-1;y++)for(int x=1;x<L-1;x++){int p=I(x,y),t[6];around(p,t);int c=0;for(int j=0;j<6;j++)c+=S[t[j]];if(c==6)inter[p]=1;if(c==6&&!V[p])Vp[p]=1;if(c>0&&c<6)D[p]=1;if(V[p])CK(c==6,"V interieur");}
    // aretes
    int e=0,ep=0,g=0,g0=0,touch=0,inttot=0,both=0,otherE=0;
    UF uf(L*L),ug(L*L);int M=0,cG=0;bool cyc=false,cycp=false;UF up(L*L);
    for(int y=1;y<L-1;y++)for(int x=1;x<L-1;x++){int p=I(x,y);M+=V[p];cG+=!V[p];
      for(int j=0;j<3;j++){int r=p+dl[j];int X=x+DX[j],Y=y+DY[j];if(X<1||Y<1||X>L-2||Y>L-2)continue;
        // deux triangles de l'arete
        int t1,t2; if(j==0){t1=2*p;t2=2*(p-L)+1;}else if(j==1){t1=2*p;t2=2*(p-1)+1;}else{t1=2*(p-1);t2=2*(p-1)+1;}
        bool in=S[t1]&&S[t2]; if(in)inttot++;
        if(V[p]||V[r]){touch++;CK(in,"cote touchant V interne");}
        if(V[p]&&V[r]){e++;if(uf.u(p,r))M--;else cyc=true;
          int v[3],a=-1,b=-1;verts(t1,v);for(int i=0;i<3;i++)if(v[i]!=p&&v[i]!=r)a=v[i];verts(t2,v);for(int i=0;i<3;i++)if(v[i]!=p&&v[i]!=r)b=v[i];if(Vp[a]&&Vp[b])both++;}
        if(!V[p]&&!V[r]){if(ug.u(p,r))cG--;
          if(Vp[p]&&Vp[r]){CK(in,"e' interne");ep++;if(!up.u(p,r))cycp=true;}
          else if(in&&(Vp[p]||Vp[r])){g++;CK(D[p]||D[r],"g vers bord");}
          else if(in){g0++;CK(D[p]&&D[r],"g0 bord");}
          if(!in&&(Vp[p]||Vp[r]))F("arete V' non interne");}
      }}
    CK(!cyc,"(b) W_k foret");CK(!cycp,"(b) W_k+1 foret");CK(M==h-e,"M=h-e");
    int nS=0,hp=0,o=0,o2=0,oD=0,full=0;
    UF ut(2*L*L);int f=0,cls=0;UF uc(2*L*L);
    for(char c:S)nS+=c;for(char c:Vp)hp+=c;f=nS;cls=nS;
    for(int y=1;y<L-1;y++)for(int x=1;x<L-1;x++)for(int d=0;d<2;d++){int t=2*I(x,y)+d;if(!S[t])continue;int v[3];verts(t,v);int a=0,b=0,c=0;for(int i=0;i<3;i++){a+=V[v[i]];b+=Vp[v[i]];c+=D[v[i]];}
      CK(a>=1&&a<=2,"triangle touche 1-2 V");CK(b<=2,"<=2 V'");if(b==1){o++;if(c==1){oD++;CK(a==1,"");}else{CK(a==2,"oppose V-V");}}
      if(!d){int w[3];nbt(t,w);for(int i=0;i<3;i++)if(S[w[i]]){if(ut.u(t,w[i]))f--;int vv[3];verts(w[i],vv);bool tv=false;for(int i1=0;i1<3;i1++)for(int i2=0;i2<3;i2++)if(v[i1]==vv[i2]&&V[v[i1]])tv=true;if(tv&&uc.u(t,w[i]))cls--;}}}
    CK(nS==6*h-2*e,"|S|=6h-2e");CK(inttot==9*h-3*e-q,"internes=9h-3e-q");CK(touch==6*h-e,"6h-e");
    int s=ep+g+g0;CK(s==3*h-2*e-q&&s==h+2*M-q,"(1)");
    CK(cls==M,"classes=M");CK(f>=1,"f>=1");CK(hp-s+M-f==cG-1,"Euler egalite");CK(s<=hp+M-1,"(2)");
    CK(h<=hp+q-M-1&&h<=hp+q-2,"(3)");minslack3=min(minslack3,(long)hp+q-M-1-h);
    if(f>1)fgt1++;if(cG>1)cGgt1++;if(M>1)Mgt1++;
    if(hp){CK(o==6*hp-4*ep,"o");CK(oD==2*g,"2g");CK(both>=o-2*g-e,"both");int qp2=perim(sset(Vp));
      CK(qp2==o-2*both,"2q'=o-2both");CK(qp2<=-6*hp+4*ep+4*g+2*e,"(4) inter");CK(-6*hp+4*ep+4*g+2*e<=-2*hp+4*M-4+2*(h-M),"(4) inter2");CK(qp2<=2*q-6,"(4)");CK(q>=6,"q>=6");minslack4=min(minslack4,2*q-6-qp2);}
    else CK(h<=q-2,"h<=q-2");
    CK(6L*h<=q*(q-1),"(e)");if(6L*h>q*(q-1)-6)eqE++;
    if(k>=1){B&U=W[k-1];B SU=sset(U);for(int i=0;i<2*L*L;i++)if(S[i]&&!SU[i]){F("S(Wk+1) dans S(Wk)");break;}}
    if(k>=2)for(int i=0;i<L*L;i++)if(V[i]&&!W[k-2][i]){F("(a)");break;}
    W.push_back(Vp);k++;
  }
  depth[k]++;maxk=max(maxk,k);
}
mt19937_64 R(12345);
int H;vector<P>cur;long cnt=0;int st[80][80];
// Redelmeier, elague aux arbres induits
void rec(vector<P>&un,int sz){ while(un.size()){P c=un.back();un.pop_back();int nb=0;for(int j=0;j<6;j++)nb+=st[c.first+DX[j]][c.second+DY[j]]==2;
   if(sz>0&&nb!=1)continue;
   st[c.first][c.second]=2;cur.push_back(c);cnt++;run(cur);
   if(sz+1<H){vector<P>nu=un,ad;for(int j=0;j<6;j++){int x=c.first+DX[j],y=c.second+DY[j];if((y>40||(y==40&&x>=40))&&!st[x][y]){st[x][y]=1;ad.push_back({x,y});nu.push_back({x,y});}}
     rec(nu,sz+1);for(auto&a:ad)st[a.first][a.second]=0;}
   cur.pop_back();st[c.first][c.second]=1;}
}
set<P> tree;int deg(P c){int n=0;for(int j=0;j<6;j++)n+=tree.count({c.first+DX[j],c.second+DY[j]});return n;}
int hexd(P c){int x=c.first,y=c.second;return max({abs(x),abs(y),abs(x+y)});}
bool haspocket(){vector<P>A(tree.begin(),tree.end());int x0=1e9,y0=1e9,x1=-1e9,y1=-1e9;for(auto&a:A){x0=min(x0,a.first);x1=max(x1,a.first);y0=min(y0,a.second);y1=max(y1,a.second);}
  L=max(x1-x0,y1-y0)+8;B V(L*L,0);for(auto&a:A)V[I(a.first-x0+4,a.second-y0+4)]=1;return pockets(sset(V))>0;}
void grow(int N,int rad,double straight,int mode){ // croissance aleatoire ; refus des ajouts creant une poche
  tree.clear();tree.insert({0,0});vector<P>fr;for(int j=0;j<6;j++)fr.push_back({DX[j],DY[j]});int rej=0;
  while((int)tree.size()<N&&fr.size()){size_t i;
    if(mode==1)i=fr.size()-1-min<size_t>(fr.size()-1,(size_t)(-log((R()%1000000+1)/1e6)*2)); else if(mode==2){i=R()%fr.size();for(int z=0;z<6;z++){size_t i2=R()%fr.size();if(hexd(fr[i2])<hexd(fr[i]))i=i2;}} else i=R()%fr.size();
    P c=fr[i];fr[i]=fr.back();fr.pop_back();if(tree.count(c)||deg(c)!=1||hexd(c)>rad)continue;
    tree.insert(c);if(tree.size()>4&&haspocket()){tree.erase(c);if(++rej>4*N)break;continue;}
    vector<int>pp{0,1,2,3,4,5};shuffle(pp.begin(),pp.end(),R);for(int j:pp)fr.push_back({c.first+DX[j],c.second+DY[j]});}
  run(vector<P>(tree.begin(),tree.end()));}
void spiral(int N,int w,vector<P>&A){ // spirale avec pas : longueurs croissantes
  A.clear();P c{0,0};A.push_back(c);int d=0;for(int s=1;(int)A.size()<N;s++){int len=(s+2)/3;for(int i=0;i<len&&(int)A.size()<N;i++){c.first+=DX[d];c.second+=DY[d];A.push_back(c);}d=(d+5)%6;}}
// recuit : minimise q a h fixe par deplacements de feuilles
void anneal(int N,long steps,double T0){vector<P>A;tree.clear();spiral(N,0,A);if(R()%2){A.clear();for(int i=0;i<N;i++)A.push_back({i%2?(i+1)/2:i/2,0}),A.back()={i,0};}
  for(auto&a:A)tree.insert(a);auto per=[&](){vector<P>B1(tree.begin(),tree.end());set<array<int,3>>S;for(auto&a:B1){int x=a.first,y=a.second;S.insert({x,y,0});S.insert({x-1,y,0});S.insert({x,y-1,0});S.insert({x-1,y,1});S.insert({x,y-1,1});S.insert({x-1,y-1,1});}int c=0;for(auto&t:S){int x=t[0],y=t[1];if(t[2]){c+=!S.count({x,y,0});c+=!S.count({x+1,y,0});c+=!S.count({x,y+1,0});}else{c+=!S.count({x,y,1});c+=!S.count({x-1,y,1});c+=!S.count({x,y-1,1});}}return c;};
  int E=per();for(long s=0;s<steps;s++){double T=T0*(1-(double)s/steps)+0.05;vector<P>B1(tree.begin(),tree.end());P a=B1[R()%B1.size()];if(deg(a)!=1)continue;tree.erase(a);P b;int tr=0;do{b=B1[R()%B1.size()];int j=R()%6;b.first+=DX[j];b.second+=DY[j];}while((tree.count(b)||deg(b)!=1||b==a)&&++tr<200);if(tr>=200){tree.insert(a);continue;}
    tree.insert(b);int E2=per();if(E2<=E||(R()%1000000)/1e6<exp((E-E2)/T))E=E2;else{tree.erase(b);tree.insert(a);} if(s%50==0)run(vector<P>(tree.begin(),tree.end()));}
  run(vector<P>(tree.begin(),tree.end()));}
void rep(const char*s){printf("== %s : arbres sans poche %ld, avec poche %ld, etapes %ld, h max %d, k max %d, marge min (3) %ld (4) %ld, W_k a egalite %ld, M>1:%ld f>1:%ld compG>1:%ld\n",s,ntrees,npocket,nsteps,maxh,maxk,minslack3,minslack4,eqE,Mgt1,fgt1,cGgt1);printf("  prof:");for(auto&d:depth)printf(" %d:%ld",d.first,d.second);puts("");for(auto&f:fails)printf("  ECHEC %s : %ld\n",f.first.c_str(),f.second);if(fails.empty())puts("  aucun echec");fflush(stdout);
 ntrees=npocket=nsteps=eqE=Mgt1=fgt1=cGgt1=0;maxh=maxk=0;depth.clear();minslack3=minslack4=1e9;}
int main(int c,char**v){string m=v[1];R.seed(atoi(v[2]));
 if(m=="ex"){H=atoi(v[3]);vector<P>u{{40,40}};st[40][40]=1;rec(u,0);printf("%ld arbres fixes h<=%d\n",cnt,H);rep("exhaustif");}
 if(m=="gr"){int n=atoi(v[3]);for(int i=0;i<n;i++){int N=20+R()%400;int rad=3+R()%14;grow(N,rad,0,0);}rep("croissance uniforme bornee");for(int i=0;i<n;i++){grow(20+R()%400,3+R()%14,0,1);}rep("serpents (profondeur)");for(int i=0;i<n;i++){grow(20+R()%400,3+R()%14,0,2);}rep("compacts");}
 if(m=="gros"){for(int i=0;i<atoi(v[3]);i++)grow(1000+R()%1500,22+R()%15,0,R()%3);rep("gros");}
 if(m=="an"){int n=atoi(v[3]);for(int i=0;i<n;i++)anneal(15+R()%90,4000,3.0);rep("recuit");}
 if(m=="sp"){vector<P>A;int n=atoi(v[3]);for(int h=1;h<=n;h++){spiral(h,0,A);run(A);}rep("spirales");
   for(int h=n+100;h<=6000;h+=531){spiral(h,0,A);run(A);}rep("grandes spirales");
   // spirale defaite : retrait aleatoire puis branches / peignes
   for(int i=0;i<2000;i++){spiral(50+R()%400,0,A);tree=set<P>(A.begin(),A.end());int r=1+R()%12;for(int z=0;z<400*r;z++){auto it=tree.begin();advance(it,R()%tree.size());P a=*it;if(deg(a)!=1)continue;tree.erase(it);P b;int tr=0;do{auto jt=tree.begin();advance(jt,R()%min<size_t>(tree.size(),50));b=*jt;int j=R()%6;b.first+=DX[j];b.second+=DY[j];}while((tree.count(b)||deg(b)!=1)&&++tr<50);if(tr>=50)tree.insert(a);else tree.insert(b);if(z>r*20)break;}run(vector<P>(tree.begin(),tree.end()));}rep("spirales perturbees");
   for(int a=1;a<=20;a++)for(int b=0;b<=20;b++)for(int sg=0;sg<4;sg++)for(int al=0;al<2;al++){A.clear();P c{0,0};A.push_back(c);for(int i=0;i<2*a;i++){int d=i%2;c.first+=DX[d];c.second+=DY[d];A.push_back(c);if(i<2*a-1){int t=(d==0)?5:2;if((d==0&&(sg&1))||(d==1&&(sg&2))){int bb=al?b:R()%(b+1);P e=c;for(int j=0;j<bb;j++){e.first+=DX[t];e.second+=DY[t];A.push_back(e);}}}}run(A);}rep("peignes simples/doubles");}
}
