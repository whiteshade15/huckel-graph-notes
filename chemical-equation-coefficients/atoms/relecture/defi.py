# From definition: multisets of n=2..k+1 species in N^k (all ranks), kernel by Gaussian elimination over Q
from itertools import product, combinations_with_replacement as cwr
from fractions import Fraction as F
from math import gcd
def kern(cols):
    n=len(cols);A=[[F(c[i]) for c in cols] for i in range(len(cols[0]))];piv=[];r=0
    for j in range(n):
        p=next((i for i in range(r,len(A)) if A[i][j]),None)
        if p is None: continue
        A[r],A[p]=A[p],A[r];x=A[r][j];A[r]=[a/x for a in A[r]]
        for i in range(len(A)):
            if i!=r and A[i][j]: f=A[i][j];A[i]=[a-f*b for a,b in zip(A[i],A[r])]
        piv.append(j);r+=1
        if r==len(A):break
    fr=[j for j in range(n) if j not in piv]
    if len(fr)!=1: return None
    v=[F(0)]*n;v[fr[0]]=F(1)
    for i,j in enumerate(piv): v[j]=-A[i][fr[0]]
    l=1
    for x in v:l=l*x.denominator//gcd(l,x.denominator)
    w=[int(x*l) for x in v];g=0
    for x in w:g=gcd(g,x)
    return [abs(x)//g for x in w] if all(w) else None
for k,S in ((1,12),(2,9),(3,4),(4,2)):
    for s in range(1,S+1):
        C=[c for c in product(range(s+1),repeat=k) if 0<sum(c)<=s];b=0;N=0
        for n in range(2,k+2):
            for X in cwr(C,n):
                w=kern(X)
                if w: N+=1;b=max(b,max(w))
        t=1 if s==1 else s*(s-1)**(k-1); print(k,s,"balanced",N,"max",b,"formula",t,b==t,flush=True)
ok=1
for k in range(1,11):
    for s in range(2,9):
        q=s-1;E=lambda i,x:[x if j==i else 0 for j in range(k)]
        X=[E(0,1)]+[[q if j==i else (1 if j==i+1 else 0) for j in range(k)] for i in range(k-1)]+[E(k-1,s)]
        ok&=(max(kern(X))==kern(X)[0]==s*q**(k-1))
print("construction",bool(ok)); print("signed",kern([(2,-1,0),(1,2,0),(0,0,3),(1,0,1)]))
