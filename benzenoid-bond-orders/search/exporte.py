# exporte.py reserve K sens T sortie : reserve flottante -> polynomes entiers (marge 1e-6 deja prise par la recherche)
import sys
from fractions import Fraction as Fr
f,K,s,T,o=sys.argv[1:6];K=int(K)
with open(o,'w') as g:
    print(K,s,T,file=g)
    for l in open(f):
        c=[int(round(Fr(float(x))*2**60)) for x in l.split()];c[0]-=2**60//10**7
        print(*c,file=g)
