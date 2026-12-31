# Partie B, r = 2 : bout hexagonal (centre + anneau de 6), anneau triangule (6,l0) par le mot equilibre, tube de k couches, autre bout tourne de t.
# Verifie : toutes ces cages ont un demi-tour ; et quel que soit k,t.
import sys; sys.dont_write_bytecode=True
from cartes import *
from math import gcd
def mot(l1,l0):
    c=l1+l0; s=pow(l1,-1,c); W=[0]*c
    for j in range(1,l1+1): W[j*s%c]=1
    return W
def cage(k,t,l1=6,l0=11,miroir=False):
    T=[]
    def bout(nom,Z,W):
        n1=[(nom,i) for i in range(l1)]
        for i in range(l1): T.append((nom+'c',n1[i],n1[(i+1)%l1]))
        a=b=0
        for x in W:
            if x: T.append((n1[a%l1],n1[(a+1)%l1],Z[b%l0])); a+=1
            else: T.append((n1[a%l1],Z[b%l0],Z[(b+1)%l0])); b+=1
    U=[[('t',j,i) for i in range(l0)] for j in range(k+1)]
    for j in range(k):
        for i in range(l0):
            T.append((U[j][i],U[j+1][i],U[j+1][(i-1)%l0])); T.append((U[j][i],U[j][(i-1)%l0],U[j+1][(i-1)%l0]))
    W=mot(l1,l0); bout('N',U[0],W); Z=U[k][t:]+U[k][:t]; bout('S',Z,W[::-1] if miroir else W)
    V={}; 
    for x in T:
        for v in x: V.setdefault(v,len(V))
    return rot_from_triangles([tuple(V[v] for v in x) for x in T])
if __name__=='__main__':
    # unicite et symetrie du mot (toutes longueurs) : seuls les mots equilibres survivent a un echange de lettres voisines suivi d'une rotation d'ordre c
    for l1 in range(2,7):
        for l0 in range(2,9):
            c=l1+l0; sols=set()
            from itertools import combinations
            for P in combinations(range(1,c-1),l1-1):
                for w0,wm in ((1,0),(0,1)):
                    W=[0]*c
                    for p in P: W[p]=1
                    W[0]=w0; W[-1]=wm; X=W[:]; X[0],X[-1]=X[-1],X[0]
                    for s in range(1,c):
                        if gcd(s,c)==1 and all(W[(i+s)%c]==X[i] for i in range(c)): sols.add(min(tuple(W[i:]+W[:i]) for i in range(c)))
            assert len(sols)==(1 if gcd(l1,l0)==1 else 0),(l1,l0,sols)
            for w in sols:
                assert min(w[::-1][i:]+w[::-1][:i] for i in range(c))==w
                m=mot(l1,l0); assert min(tuple(m[i:]+m[:i]) for i in range(c))==w
    print('mots : unique ssi pgcd=1, symetrique par reflexion : 2<=l1<=6, 2<=l0<=8 OK')
    for k in range(1,8):
        tot=0; res=set()
        for t in range(11):
            for mi in (False,True):
                try: R=cage(k,t,miroir=mi)
                except AssertionError: continue
                if any(len(r) not in (5,6) for r in R): continue
                A=list(isos(R,R)); demi=[m for s,m in A if s==1 and ordre(m)==2]
                tot+=1; o=[ (x['M'],x['r'],x['c'],x['connexe'],x['ordre'],x['sens']) for _,x in analyse(R)[1]]
                assert demi
                res.add((isole(R),len(A),tuple(sorted(set(o)))))
        print('k',k,'atomes',2*len(R)-4,'cages',tot,'demi-tour toujours present ;',sorted(res))
