# Contrôles : E de quelques géométries (comparaison avec les tables I-II de arXiv 2602.10779), seuils, majorisation.
import itertools, math
from fractions import Fraction
import sympy as sp
def angles_exact(P):
    # cosinus exacts (sympy) des angles entre vecteurs ; multiplicités
    from collections import Counter
    C=Counter()
    for a,b in itertools.combinations(P,2):
        c=sp.nsimplify(sp.simplify(sum(x*y for x,y in zip(a,b))/sp.sqrt(sum(x*x for x in a)*sum(y*y for y in b))))
        C[sp.simplify(c)]+=1
    return C
def E(C):
    N=sum(C.values()); return math.log2(N)+sum(m/N*math.log2(m/N) for m in C.values())
phi=(1+sp.sqrt(5))/2
ico=[(0,s1,s2*phi) for s1 in (1,-1) for s2 in (1,-1)]+[(s1,s2*phi,0) for s1 in (1,-1) for s2 in (1,-1)]+[(s2*phi,0,s1) for s1 in (1,-1) for s2 in (1,-1)]
cubo=[p for p in itertools.product((-1,0,1),repeat=3) if sum(abs(x) for x in p)==2]
octa=[p for p in itertools.product((-1,0,1),repeat=3) if sum(abs(x) for x in p)==1]
cube=list(itertools.product((-1,1),repeat=3))
for name,P in [("icosaedre",ico),("cuboctaedre",cubo),("octaedre",octa),("cube",cube),("icosaedre moins un sommet",ico[1:])]:
    C=angles_exact(P); print(name,len(P),sorted(C.values(),reverse=True),"E=%.4f"%E(C))
E_ico=E(angles_exact(ico)); print("E_ico exact = log2(66) - H(30,30,6) =",E_ico)
