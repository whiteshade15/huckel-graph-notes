#!/usr/bin/env python3
"""Exhaustive check, from the definition: for k elements and at most s atoms per species,
the largest coefficient of a uniquely balanced equation.  Every (k+1)-subset of nonzero
columns with sum <= s and rank k is tried; coefficients = maximal minors / gcd.
(Lower rank r < k is the same search with fewer rows once rows are independent; it is
covered here because columns with coefficient 0 are allowed.)"""
from itertools import combinations, product
from math import gcd
import sys
def det(M):
    n=len(M)
    if n==1: return M[0][0]
    if n==2: return M[0][0]*M[1][1]-M[0][1]*M[1][0]
    return sum((-1)**j*M[0][j]*det([r[:j]+r[j+1:] for r in M[1:]]) for j in range(n) if M[0][j])
def f(k,s):
    cols=[c for c in product(range(s+1),repeat=k) if 0<sum(c)<=s]
    best=0;arg=None
    for S in combinations(cols,k+1):
        d=[det([list(c) for c in S[:i]+S[i+1:]]) for i in range(k+1)]
        g=0
        for x in d: g=gcd(g,x)
        if g:
            m=max(map(abs,d))//g
            if m>best: best,arg=m,S
    return best,arg
if __name__=="__main__":
    ok=True
    for k,smax in ((1,8),(2,8),(3,5),(4,2)):
        for s in range(2,smax+1):
            b,a=f(k,s); t=s*(s-1)**(k-1); ok&=(b==t)
            print(k,s,b,"formula",t,b==t,a,flush=True)
    print("ALL",ok)
