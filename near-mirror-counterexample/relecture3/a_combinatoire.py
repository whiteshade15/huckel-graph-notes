"""Verifs combinatoires locales de PREUVE.md : 6.2 (polygone), 6.3 (iii) (mot), (vii) (comptages)."""
from itertools import combinations, product
from math import gcd
# --- 6.2 : polygone a n=c+3 coins, triangulation X, bascule d'une corde, eta diedral, orbite unique
def cross(p,q,n):
    a,b=p; return (len({a,b}&set(q))==0) and ((a<q[0]<b)!=(a<q[1]<b))
def triangs(n):
    D=[(i,j) for i in range(n) for j in range(i+2,n) if (i,j)!=(0,n-1)]
    for S in combinations(D,n-3):
        if all(not cross(p,q,n) for p,q in combinations(S,2)): yield frozenset(S)
print("6.2 : (c, nb de solutions, rotations?, ordre)")
for n in range(4,10):
    sols=[]; allT=set(triangs(n))
    for X in allT:
        for AB in X:
            for Y in allT:
                if len(X&Y)==n-4 and AB not in Y:
                    CD=next(iter(Y-X))
                    for sg in (1,-1):
                        for k in range(n):
                            f=lambda d:tuple(sorted(((sg*d[0]+k)%n,(sg*d[1]+k)%n)))
                            seq=[CD]
                            for _ in range(n-3): seq.append(f(seq[-1]))
                            if seq[-1]==AB and set(seq[1:])==X and set(seq[:-1])==Y: sols.append((sg,k))
    print("  c=%d"%(n-3),len(sols),sorted(set(sols)))
# --- 6.3 (iii)
print("6.3 (iii) : tous les mots circulaires avec a1=l1 lettres 1")
bad=0
for l1 in range(2,10):
    for l2 in range(2,10):
        c=l1+l2
        if c>15: continue
        W=set()
        for P in combinations(range(c),l1):
            w=[2]*c
            for i in P: w[i]=1
            if w[-1]==w[0]: continue
            we=w[:]; we[-1],we[0]=w[0],w[-1]
            for s in range(c):
                if gcd(s,c)==1 and all(w[(i+s)%c]==we[i] for i in range(c)): W.add(tuple(w))
        classes={min(w[i:]+w[:i] for i in range(c)) for w in W}
        mir=all(min(w[::-1][i:]+w[::-1][:i] for i in range(c)) in classes for w in W)
        ok=(len(classes)==(1 if gcd(l1,l2)==1 else 0)) and mir
        if not ok: bad+=1; print("  ECHEC",l1,l2,len(classes),mir)
print("  echecs :",bad)
# --- 6.3 (vii)
print("6.3 (vii) : solutions (type,l,j,l0,delta0,P0)")
for nom,l,dK,jm in(("arete",2,1,1),("triangle",3,2,1),("roue5",5,3,2),("roue6",6,3,3)):
    for j in range(1,jm+1):
        l0=(6-dK)*l-j-l
        for d0 in range(2,7):
            P0=l0*(6-d0)-l-l0
            if 0<=P0<=l0//2: print("  ",nom,l,j,l0,d0,P0,"pgcd",gcd(l,l0))
