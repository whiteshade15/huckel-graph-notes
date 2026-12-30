"""Realisation : N=[M|v] k x (k+1), mineurs maximaux polynomes en m ; pgcd 1 et tous non nuls dans la classe de m voulue."""
import itertools,sympy as sp
from math import gcd
from functools import reduce
m=sp.symbols('m')
o=m-1
CAS=[ (2,[[1,m],[m,0]],m**2,lambda x:True,1),
 (3,[[1,m,m],[m,o,0],[m,0,m]],2*m**3-2*m**2+m,lambda x:True,2),
 (4,[[1,m,0,m],[0,1,m,m],[m,0,1,m],[m,m,m,0]],3*m**4-3*m**3+3*m**2,lambda x:x%3!=2,3),
 (4,[[o,0,m,0],[0,o,m,m],[m,m,1,0],[m,0,0,m]],3*m**4-3*m**3+2*m**2-m,lambda x:x%3==2,2),
 (5,[[1,0,0,m,m],[0,1,m,0,m],[0,m,o,m,0],[m,0,m,o,0],[m,m,0,0,m]],5*m**5-4*m**4+6*m**3-4*m**2+m,lambda x:x%2==0,2),
 (5,[[o,0,0,m,m],[0,1,m,0,m],[0,m,o,m,0],[m,0,m,1,0],[m,m,0,0,m]],5*m**5-4*m**4+5*m**3-2*m**2+m,lambda x:x%2==1,3)]
def minors(M,v):
    k=len(M);A=sp.Matrix(M).row_join(sp.Matrix(v));return [sp.expand(A.extract(list(range(k)),[j for j in range(k+1) if j!=i]).det(method='berkowitz')) for i in range(k+1)]
for k,M,f,cl,m0 in CAS:
    done=False
    for v in itertools.product([0,1,o,m],repeat=k):
        p=minors(M,v)
        if any(q==0 for q in p): continue
        if sp.expand(p[-1]-f)!=0 and sp.expand(p[-1]+f)!=0: raise SystemExit("det")
        fs=[sp.lambdify(m,q) for q in p]
        test=[x for x in range(max(m0,2),61) if cl(x)]
        if any(reduce(gcd,[abs(int(g(x))) for g in fs])!=1 or any(g(x)==0 for g in fs) for x in test): continue
        # preuve : le pgcd en m divise tous les resultants deux a deux (non nuls) ; puis residus de la classe modulo leurs premiers
        c=0
        for a,b in itertools.combinations(p,2):
            if sp.degree(a,m)<1 or sp.degree(b,m)<1:
                c=gcd(c,int(a) if sp.degree(a,m)<1 else int(b)); continue
            c=gcd(c,int(sp.resultant(a,b,m)))
        if c==0: continue
        ok=True
        for q in sp.factorint(c):
            for r in range(q*6):   # classe definie modulo 1, 2 ou 3 : q*6 residus couvrent toutes les combinaisons
                if cl(r) and all(int(g(r))%q==0 for g in fs): ok=False
        # racines entieres >=m0
        for g in p:
            if any(x.is_integer and x>=max(m0,2) and cl(int(x)) for x in sp.roots(g,m,filter='Z')): ok=False
        if ok:
            print(f"k={k} f={f}  M={M} v={v}\n   mineurs {[sp.factor(q) for q in p]}\n   pgcd des resultants {c}, residus de la classe verifies : pgcd 1 pour tout m>={max(m0,2)} de la classe");done=True;break
    if not done: print("k",k,"ECHEC",f)
