# f_k(1) direct : toutes les familles de k+1 colonnes 0/1, isomeres compris ; k<=4 exhaustif, k=5 exemple
import itertools
from math import gcd
import numpy as np
def det(M):
    n=len(M)
    if n==1:return M[0][0]
    return sum((-1)**j*M[0][j]*det([r[:j]+r[j+1:] for r in M[1:]]) for j in range(n) if M[0][j])
def ker(N):
    k=len(N);p=[(-1)**i*det([r[:i]+r[i+1:] for r in N]) for i in range(k+1)];g=0
    for x in p:g=gcd(g,x)
    return [x//g for x in p] if g else None
for k in (1,2,3,4):
    cols=[c for c in itertools.product((0,1),repeat=k) if any(c)];b=0
    for S in itertools.combinations_with_replacement(cols,k+1):
        q=ker([list(r) for r in zip(*S)])
        if q and max(map(abs,q))>b:b=max(map(abs,q))
    print(k,b)
import random;random.seed(1);b=0;cols=[c for c in itertools.product((0,1),repeat=5) if any(c)]
for _ in range(20000):
    q=ker([list(r) for r in zip(*random.sample(cols,6))])
    if q and max(map(abs,q))>b:b=max(map(abs,q));w=q
print(5,b,w)
