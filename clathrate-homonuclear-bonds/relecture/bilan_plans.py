"""Quels sous-reseaux d'indice <=8 sont couverts par une borne de transfert (sans la preuve ni SAT) ?"""
import sys;sys.argv=['x','1']
from minimum import *
from fractions import Fraction as Fr
C=[(((1,0,0),(0,1,0)),Fr(18)),(((1,-1,0),(0,0,1)),Fr(52,3)),(((1,0,1),(0,1,1)),Fr(17)),(((1,0,0),(0,2,0)),Fr(35,2)),(((1,1,0),(1,-1,0)),Fr(52,3)),(((1,0,0),(0,1,2)),Fr(52,3))]
G=[lambda v,p=p,s=s:tuple(s[j]*v[p[j]] for j in range(3)) for p in itertools.permutations(range(3)) for s in itertools.product((1,-1),repeat=3)]
for n in range(1,9):
    tot=0;ok=0;non=[]
    for H in hnf(n):
        tot+=1; b=[l for (p,q),l in C for g in G if reduc(g(p),H)==(0,0,0)==reduc(g(q),H)]
        if b: ok+=1
        else: non.append(H)
    print(n,'sous-reseaux',tot,'couverts',ok,'non couverts',non[:4])
