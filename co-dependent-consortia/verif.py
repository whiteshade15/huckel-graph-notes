#!/usr/bin/env python3
"""Verification exacte des contre-exemples (m = n-1, milieu alimente).  python3 verif.py > verif.txt
Le champ de vecteurs est construit a partir de la LISTE DES REACTIONS (action de masse), pas recopie.
A : poison (un phenotype par souche).  B : interrupteur (aucun poison, souche n a deux phenotypes a, b)."""
from fractions import Fraction as F
from itertools import product
import random, z3
def reseau(n, var, kn=None):
    """especes : ('y',s) s=1..n-1, ('y',n) ou ('a'),('b'), ('z',j) j=1..n-1. reaction = (reactifs, produits, k)"""
    m=n-1; R=[]; nn=('a',) if var=='B' else ('y',n)
    for j in range(1,n): R.append(({}, {('z',j):1}, F(1)))               # apport
    for s in range(1,n):
        y=('y',s); R.append(({y:1,('z',s):1},{y:2},F(1)))                # mange p_s
        if s<n-1: R.append(({y:1},{y:1,('z',s+1):1},F(1)))               # fabrique p_{s+1}
    R.append(({nn:1},{nn:2},F(n) if kn is None else F(kn)))              # se reproduit seule
    R.append(({nn:1},{nn:1,('z',1):1},F(2)))
    for j in range(2,n): R.append(({nn:1},{nn:1,('z',j):1},F(1)))
    for j in range(1,n): R.append(({nn:1,('z',j):1},{('b',):1} if var=='B' else {},F(1)))
    if var=='B': R.append(({('b',):1},{('b',):2},F(1,2)))
    sp=sorted({x for r in R for x in list(r[0])+list(r[1])}, key=str)
    for x in sp: R.append(({x:1},{},F(1)))                               # disparition, constante 1
    return sp,R
def champ(sp,R,c,cst=lambda f:f):
    d={x:0 for x in sp}
    for a,b,k in R:
        fl=cst(k)
        for x,e in a.items():
            for _ in range(e): fl=fl*c[x]
        for x in set(a)|set(b): 
            e=b.get(x,0)-a.get(x,0)
            if e: d[x]=d[x]+e*fl
    return d
def souches(n,var): return [[('y',s)] for s in range(1,n)]+[[('a',),('b',)] if var=='B' else [('y',n)]]
q=lambda f: z3.Q(f.numerator,f.denominator)
def existe(n,var,presentes,kn=None):
    sp,R=reseau(n,var,kn); c={x:z3.Real('_'.join(map(str,x))) for x in sp}; d=champ(sp,R,c,q)
    S=z3.Solver(); S.set('timeout',120000)
    S.add([c[x]>=0 for x in sp]); S.add([d[x]==0 if x[0]=='z' else d[x]>=0 for x in sp])
    for i,g in enumerate(souches(n,var)):
        S.add(sum(c[x] for x in g)>0 if i in presentes else z3.And([c[x]==0 for x in g]))
    return str(S.check())
print("1. Etat ou toutes les souches vivent : derivees exactement nulles")
for var in 'AB':
    for n in range(2,11):
        sp,R=reseau(n,var); c={x:F(1) for x in sp}
        if var=='B': c[('b',)]=F(2*(n-1))
        assert all(v==0 for v in champ(sp,R,c).values())
    print("  ",var,"n = 2..10 : OK")
print("2. Etats mixtes, chaque sous-ensemble propre non vide (z3, reels exacts) : attendu unsat")
for var in 'AB':
    for n in (2,3,4):
        r=[existe(n,var,[i for i in range(n) if b>>i&1]) for b in range(1,2**n-1)]
        print("  ",var,"n =",n,":",len(r),"sous-ensembles,",sorted(set(r)))
print("3. Reglage : constante de reproduction de la souche n changee de n a n+1/100 ou n-1/100")
for var in 'AB':
    for n in (2,3):
        for kn in (F(n)+F(1,100),F(n)-F(1,100)):
            mix=[p for b in range(1,2**n-1) for p in [[i for i in range(n) if b>>i&1]] if existe(n,var,p,kn)=='sat']
            print("  ",var,"n =",n,"k =",kn,": tous vivants",existe(n,var,range(n),kn),"; mixtes possibles (souches)",[[i+1 for i in p] for p in mix])
print("3b. Exemples C et D (relecteur) : etat complet exact, puis etats mixtes (attendu unsat) ; D avec u = racine de p")
def generique(sp,R,st,complet,rac=()):
    c={x:F(v) for x,v in complet.items()}; assert all(v==0 for v in champ2(sp,R,c,rac).values())
    out=[]
    for b in range(1,2**len(st)-1):
        c={x:z3.Real(x) for x in sp}; d=champ2(sp,R,c,rac,q); S=z3.Solver(); S.set('timeout',120000)
        S.add([c[x]>=0 for x in sp]); S.add([d[x]==0 if x in 'pq' else d[x]>=0 for x in sp])
        for i,g in enumerate(st): S.add(sum(c[x] for x in g)>0 if b>>i&1 else z3.And([c[x]==0 for x in g]))
        out.append(str(S.check()))
    return out
def champ2(sp,R,c,rac,cst=lambda f:f):   # rac : especes dont la variable est la racine carree de la concentration
    d={x:0 for x in sp}
    for a,b,k in R:
        fl=cst(F(k))
        for x,e in a.items():
            for _ in range(int(e*2) if x in rac else int(e)): fl=fl*c[x]
        for x in set(a)|set(b):
            e=F(b.get(x,0))-F(a.get(x,0))
            if e: d[x]=d[x]+cst(e)*fl
    return d
RC=[({},{'p':1},1),({},{'q':1},1),({'a':1},{'a':2},1),({'b':1},{'b':2},F(3,2)),({'a':1,'p':1},{'b':1},1),({'b':1,'q':1},{'a':1},1),({'b':1},{'b':1,'q':1},2),
 ({'e':1,'q':1},{'e':2},1),({'c':1},{'c':2},2),({'d':1},{'d':2},F(1,2)),({'c':1,'p':1},{'d':1},1),({'c':1},{'c':1,'p':1},2)]+[({x:1},{},2 if x=='a' else 1) for x in 'pqabecd']
print("   C :",generique('pqabecd',RC,['ab','e','cd'],dict(p=1,q=1,a=1,b=2,e=2,c=1,d=2)))
RD=[({},{'p':1},1),({'s':1,'p':1},{'s':2},1),({'t':1,'p':F(1,2)},{'t':2},3),({'t':1,'p':1},{},2),({'t':1},{'t':1,'p':1},5)]+[({x:1},{},1) for x in 'pst']
sD=[x for x in [F(3,2)]]
print("   D :",generique('pst',RD,['s','t'],dict(p=1,s=sD[0],t=1),('p',)))
print("4. Lemme K (test flottant, pas une preuve) : t -> lambda(D+tK) decroissante")
import numpy as np; rg=np.random.default_rng(1); pire=-9
for _ in range(3000):
    h=rg.integers(2,6); K=rg.exponential(size=(h,h))*(rg.random((h,h))<.6); np.fill_diagonal(K,0); K-=np.diag(K.sum(0)); Dg=np.diag(rg.normal(size=h)*2)
    l=[np.linalg.eigvals(Dg+t*K).real.max() for t in np.linspace(0,3,13)]; pire=max(pire,max(np.diff(l)))
print("   plus grande hausse sur 3000 tirages :",f"{pire:.1e}")
