"""Majorant local du determinant. Pour B 0/1 inversible, lignes et colonnes de somme <=3 :
 log det(BB^T) = moyenne sur les ordres de somme_v log dist^2(v, lignes precedentes) <= somme_v phi(voisinage de v),
 phi = somme_S |S|!(k-|S|)!/(k+1)! * log(det G[S+v]/det G[S]), S parties des k lignes voisines de v (partageant une colonne).
Enumere TOUS les neighbourhoods possibles et trie phi. Bornes : exp(phi/2) par ligne. Determinants entiers exacts."""
import itertools, math, sys
from fractions import Fraction
from math import factorial as f, log
def det(M):
    n=len(M); 
    if n==0: return 1
    M=[r[:] for r in M]; p=1; s=1
    for k in range(n-1):
        if M[k][k]==0:
            for i in range(k+1,n):
                if M[i][k]: M[k],M[i]=M[i],M[k]; s=-s; break
            else: return 0
        for i in range(k+1,n):
            for j in range(k+1,n): M[i][j]=(M[i][j]*M[k][k]-M[i][k]*M[k][j])//p
        p=M[k][k]
    return s*M[-1][-1]
def phi(G,k):  # G : gram, indice 0 = v
    D=[0]*(1<<(k+1))
    for S in range(1<<(k+1)):
        I=[i for i in range(k+1) if S>>i&1]; D[S]=det([[G[i][j] for j in I] for i in I])
        if D[S]<=0: return None
    t=0
    for S in range(1<<k):
        c=bin(S).count('1'); t+=f(c)*f(k-c)/f(k+1)*log(D[2*S+1]/D[2*S])
    return t
def canon(cols,k):
    best=None
    # invariant simple suffisant pour dedoublonner : tri des gram par signature
    return tuple(sorted(cols))
res={}; seen=set(); nb=0
def colonnes_v():
    # colonnes de v : chacune contient 0,1 ou 2 autres lignes ; une ligne peut etre dans plusieurs colonnes de v
    for d in (1,2,3):
        for sizes in itertools.combinations_with_replacement((0,1,2),d):
            def rec(i,cur,k):
                if i==d: yield cur,k; return
                s=sizes[i]
                pool=list(range(1,k+1+s))
                for T in itertools.combinations(pool,s):
                    new=[x for x in T if x>k]
                    if new!=list(range(k+1,k+1+len(new))): continue
                    yield from rec(i+1,cur+[T],k+len(new))
            yield from ((d,c,k) for c,k in rec(0,[],0))
done=set()
for d,cv,k in colonnes_v():
    key=(d,tuple(sorted(cv)))
    if key in done: continue
    done.add(key)
    used=[0]*(k+1)
    for T in cv:
        for x in T: used[x]+=1
    if any(u>3 for u in used): continue
    cand=[T for s in (2,3) for T in itertools.combinations(range(1,k+1),s)]
    def rec(i,cap,cur):
        yield cur
        for a in range(i,len(cand)):
            T=cand[a]
            if all(cap[x]>0 for x in T):
                c2=cap[:]
                for x in T: c2[x]-=1
                yield from rec(a,c2,cur+[T])
    for ex in rec(0,[3-u for u in used],[]):
        cap=[3-u for u in used]
        for T in ex:
            for x in T: cap[x]-=1
        base=[[0]*(k+1) for _ in range(k+1)]; base[0][0]=d
        for T in list(cv):
            for x in T: base[0][x]+=1; base[x][0]+=1
        for T in list(cv)+ex:
            for x in T:
                for y in T: base[x][y]+=1
        # dedoublonnage par permutation des voisins : signature triee
        sig0=(d,k,tuple(sorted((tuple(sorted(base[x][y] for y in range(1,k+1) if y!=x)),base[x][x],base[0][x],cap[x]) for x in range(1,k+1))),tuple(sorted(sorted(sum(1 for y in range(1,k+1) for z in range(y+1,k+1) if base[x][y] and base[x][z] and base[y][z] and x not in(y,z)) for x in range(1,k+1)))))
        for si in itertools.product(*[range(cap[x]+1) for x in range(1,k+1)]):
            if si!=tuple(cap[1:]) and '-tout' not in sys.argv: continue  # voir monotonie dans la note ; -tout enumere aussi les degres plus petits
            sig=(sig0,tuple(sorted(si)))
            G=[r[:] for r in base]
            for x in range(1,k+1): G[x][x]+=si[x-1]
            key=(tuple(sorted(cv)),tuple(sorted(ex)),si)
            p=phi(G,k); nb+=1
            if p is None: continue
            q=sum(Fraction(1,len(T)+1) for T in cv)
            fano=(d==3 and k==6 and all(len(T)==2 for T in cv) and all(base[x][y]==1 for x in range(7) for y in range(7) if x!=y))
            ferme=(sum(si)==0 and all(len(T)==3 for T in ex))  # composante entiere : v et ses voisins
            z=(round(p,10),q,fano,ferme)
            if z not in res: res[z]=(d,cv,ex,si)
L=list(res); print("neighbourhoods:",nb,"couples (phi,poids) distincts:",len(L)," 24^(1/7)=%.9f"%24**(1/7))
F=[z for z in L if z[2]]; print("Fano :",[(math.exp(z[0]/2),str(z[1])) for z in F])
# lagrangien : somme sur v de (poids_v - 1) = 0 car chaque colonne non vide compte 1 et il y a autant de colonnes que de lignes
def opt(X):
    M=lambda mu: max(z[0]-mu*(float(z[1])-1) for z in X)
    return min((M(i/10000),i/10000) for i in range(0,5001))
for nom,X in (("tous",L),("hors Fano",[z for z in L if not z[2]]),("hors neighbourhoods fermes",[z for z in L if not z[3]])):
    b,mu=opt(X); print("%s : mu=%.4f  borne par ligne exp(max/2)=%.9f"%(nom,mu,math.exp(b/2)))
print("fermes :",[(round(math.exp(z[0]/2),6),str(z[1]),res[z][1:3]) for z in L if z[3]][:20])
for v,z in sorted(((z[0]-mu*(float(z[1])-1),z) for z in X),reverse=True)[:6]: print("%.7f"%math.exp(v/2),"poids",z[1],res[z])
