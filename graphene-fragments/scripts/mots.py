# Verifie sum q^inv = (1-q^p)/prod (q;q)_{a_i} par engendrement direct des mots periodiques, et la limite Theta.
import sys,itertools; sys.path.insert(0,__file__.rsplit('/',1)[0]); from formule import *
def canon(w,p):                              # fenetre -> representant a decalage d'indice pres
    r=[]; L=list(w)
    for s in range(p):
        v=L[s:]+[x+6 for x in L[:s]]; m=v[0]//6; r.append(tuple(x-6*m for x in v))
    return min(r)
def niveaux(a,K):
    p=sum(a); w=tuple(i for i in range(6) for _ in range(a[i])); cur={canon(w,p)}; out=[1]
    for k in range(K):
        nx=set()
        for w in cur:
            e=list(w)+[w[0]+6]
            for j in range(p):
                if e[j]<e[j+1]:
                    v=list(w)
                    if j<p-1: v[j],v[j+1]=v[j+1],v[j]
                    else: v[p-1],v[0]=w[0]+6,w[p-1]-6
                    nx.add(canon(v,p))
        cur=nx; out.append(len(cur))
    return out
def gf(a,K):
    p=sum(a); r=[prod(tuple(a),k) for k in range(K+1)]
    return [r[k]-(r[k-p] if k>=p else 0) for k in range(K+1)]
if __name__=="__main__":
    n=0
    for a in itertools.product(range(4),repeat=6):
        if 3<=sum(a)<=8 and sum(x>0 for x in a)>=2 and n<4000:
            n+=1; assert niveaux(a,7)==gf(a,7),a
    print("serie des mots : ok sur",n,"types, inversions <= 7 (au-dela de p pour p<=6)")
    assert [n for n in range(1,2001) if c(n)==1]==[6*s*s for s in range(1,19)]; print("c(N)=1 ssi N=6s^2 : ok N<=2000")
