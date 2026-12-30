// Verificateur RUP direct (avant), clauses surveillees ; suppressions ignorees (sans danger : garder une clause impliquee est correct).
#include <bits/stdc++.h>
using namespace std; int nv; vector<vector<int>>C; vector<vector<int>>W; vector<signed char>val; vector<int>tr; size_t qh=0;
int ix(int l){return l>0?2*l:-2*l+1;} int V(int l){return l>0?val[l]:-val[-l];}
void as(int l){val[abs(l)]=l>0?1:-1;tr.push_back(l);}
bool prop(){while(qh<tr.size()){int f=-tr[qh++];auto&w=W[ix(f)];size_t j=0;for(size_t i=0;i<w.size();i++){auto&c=C[w[i]];if(c[0]==f)swap(c[0],c[1]);if(V(c[0])==1){w[j++]=w[i];continue;}bool mv=false;for(size_t k=2;k<c.size();k++)if(V(c[k])!=-1){swap(c[1],c[k]);W[ix(c[1])].push_back(w[i]);mv=true;break;}if(mv)continue;int id=w[i];w[j++]=id;if(V(c[0])==-1){for(i++;i<w.size();i++)w[j++]=w[i];w.resize(j);return false;}as(c[0]);}w.resize(j);}return true;}
bool addc(vector<int>c){sort(c.begin(),c.end());c.erase(unique(c.begin(),c.end()),c.end());stable_partition(c.begin(),c.end(),[](int l){return V(l)!=-1;});if(c.empty()||V(c[0])==-1)return false;
 if(c.size()==1||V(c[1])==-1){if(V(c[0])==0)as(c[0]);if(c.size()==1)return prop();}C.push_back(c);W[ix(c[0])].push_back(C.size()-1);W[ix(c[1])].push_back(C.size()-1);return prop();}
int main(int,char**a){ifstream f(a[1]),g(a[2]);string s;int m;f>>s>>s>>nv>>m;W.resize(2*nv+2);val.assign(nv+1,0);bool ok=true;for(int i=0;i<m;i++){vector<int>c;int l;while(f>>l&&l)c.push_back(l);ok=ok&&addc(c);}
 if(!ok){puts("conflit initial");return 0;}long n=0;while(getline(g,s)){if(s.empty()||s[0]=='d')continue;stringstream t(s);vector<int>c;int l;while(t>>l&&l)c.push_back(l);n++;
  size_t mk=tr.size(),q=qh;bool r=false;for(int l:c){if(V(l)==1){r=true;break;}if(V(l)==0)as(-l);}if(!r)r=!prop();while(tr.size()>mk){val[abs(tr.back())]=0;tr.pop_back();}qh=q;
  if(!r){printf("ECHEC lemme %ld\n",n);return 1;}if(c.empty()||!addc(c)){printf("VERIFIE : clause vide derivee apres %ld lemmes\n",n);return 0;}}
 puts("pas de clause vide");return 1;}
