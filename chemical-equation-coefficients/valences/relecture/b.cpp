#define main main_a
#include "a.cpp"
#undef main
int main(int ac,char**av){ // s w1..wk : print max+arg
 int s=atoi(av[1]);k=ac-2;V w;for(int i=2;i<ac;i++)w.push_back(atoi(av[i]));vector<V>S,arg;V c(k,0);gen(k,s,w,c,0,s,S);ll h=solve(S,&arg);printf("s=%d w=",s);for(int x:w)printf("%d ",x);printf("|S|=%zu H=%lld:",S.size(),h);for(auto&v:arg){printf(" (");for(int x:v)printf("%d ",x);printf("\b)");}puts("");}
