#!/usr/bin/env python3
"""Checks for note.md.  python3 verifie.py
1. realisability criterion against a direct search of connected multigraphs (N<=5, degrees<=5);
2. the constructions of Theorems 1 and 2 (all species realisable, coefficient = formula);
3. Theorem 2 from the definition (all triples of species) for s <= 24."""
from itertools import combinations, combinations_with_replacement, product
from math import gcd
from functools import lru_cache
from fractions import Fraction as F
def crit(d): W=sum(d); return len(d)>=2 and W%2==0 and W>=2*(len(d)-1) and 2*max(d)<=W
def direct(d):
    n=len(d); E=list(combinations(range(n),2))
    def go(i,rem,comp):
        if i==len(E): return not any(rem) and len(set(comp))==1
        a,b=E[i]
        for m in range(min(rem[a],rem[b])+1):
            r=list(rem); r[a]-=m; r[b]-=m; c=comp
            if m and comp[a]!=comp[b]: c=[comp[a] if x==comp[b] else x for x in comp]
            if go(i+1,r,c): return True
        return False
    return n>=2 and go(0,list(d),list(range(n)))
print("criterion",all(crit(d)==direct(d) for n in range(2,6) for d in combinations_with_replacement(range(1,6),n)))
def ok(c,w): return crit([w[i] for i in range(len(c)) for _ in range(c[i])])
def det(M):
    M=[[F(x) for x in r] for r in M];n=len(M);d=F(1)
    for i in range(n):
        p=next((r for r in range(i,n) if M[r][i]),None)
        if p is None:return 0
        if p!=i:M[i],M[p]=M[p],M[i];d=-d
        d*=M[i][i]
        for r in range(i+1,n):
            f=M[r][i]/M[i][i]
            for c in range(i,n):M[r][c]-=f*M[i][c]
    return int(d)
def coef_last(cols):
    k=len(cols)-1; d=[abs(det([[c[r] for c in cols[:i]+cols[i+1:]] for r in range(k)])) for i in range(k+1)]
    g=0
    for x in d:g=gcd(g,x)
    return d[-1]//g
def vec(k,**e):
    v=[0]*k
    for a,x in e.items(): v[int(a[1:])]+=x
    return v
A=B=C=True; n=[0,0,0]
for s in range(3,11):
    q=s-1
    for k in range(1,6):
        for w in combinations_with_replacement((8,6,4,2),k):          # decreasing even valences
            # last block = largest valence, chain = the others in decreasing order
            w=w[1:]+w[:1]
            if k==1: cols=[[s],[q]]
            else:
                cols=[vec(k,**{f"_{i}":q,f"_{i+1}":1}) for i in range(k-2)]+[vec(k,**{f"_{k-2}":q}),vec(k,**{f"_{k-1}":s}),vec(k,_0=1,**{f"_{k-1}":q})]
            A&=all(ok(c,w) and sum(c)<=s for c in cols) and coef_last(cols)==s*q**(k-1); n[0]+=1
        if s%2==0:
            for w in combinations_with_replacement((9,7,5,3),k):
                cols=[vec(k,**{f"_{i}":q,f"_{i+1}":1}) for i in range(k-1)]+[vec(k,**{f"_{k-1}":s}),vec(k,_0=2)]
                B&=all(ok(c,w) and sum(c)<=s for c in cols) and coef_last(cols)==s*q**(k-1)//2; n[1]+=1
        if k>=2:
            for w in combinations_with_replacement((40,14,6,4,2),k-1):
                for o in (3,5,7):
                    if s%2==0:                                          # evens chain, then O_s
                        W=w+(o,)
                        cols=[vec(k,**{f"_{i}":q,f"_{i+1}":1}) for i in range(k-2)]+[vec(k,**{f"_{k-2}":q}),vec(k,**{f"_{k-1}":s}),vec(k,_0=2,**{f"_{k-1}":2})]
                    else:
                        if s==3: continue                               # part 1 on the even elements
                        L,ev=w[0],w[1:]
                        if ev and ev[0]>q*o: continue
                        W=(o,)+ev+(L,)
                        cols=[vec(k,**{f"_{i}":q,f"_{i+1}":1}) for i in range(k-2)]+[vec(k,**{f"_{k-2}":q}),vec(k,**{f"_{k-1}":s}),vec(k,_0=2,**{f"_{k-1}":2})]
                    C&=all(ok(c,W) and sum(c)<=s for c in cols) and coef_last(cols)==s*q**(k-1)//2; n[2]+=1
print("Theorem 1 constructions: all even",A,"all odd",B,"one odd",C,n)
def best(w,s):
    S=[(a,b) for a in range(s+1) for b in range(s+1-a) if ok((a,b),(w,1))]
    m=1
    for x,y,z in combinations(S,3):
        d=(abs(x[0]*y[1]-x[1]*y[0]),abs(x[0]*z[1]-x[1]*z[0]),abs(y[0]*z[1]-y[1]*z[0])); g=gcd(*d)
        if g: m=max(m,max(d)//g)
    return m
T=True
for s in range(3,25):
    o,c=best(2,s),best(4,s); nn=best(3,s); m=s//2
    T&= o==s and c==s*((s+1)//3) and (s<4 or nn==m*(m+1))
    print(s,"O/H",o,"N/H",nn,"C/H",c)
print("Theorem 2 for s<=24:",T)
# 4. explicit families of Theorem 2, s <= 400
def c3(M1,M2,v,w,s):
    assert all(ok(c,(w,1)) and sum(c)<=s for c in (M1,M2,v)),(M1,M2,v)
    a=abs(M1[0]*M2[1]-M1[1]*M2[0]);b=abs(M1[0]*v[1]-M1[1]*v[0]);c=abs(M2[0]*v[1]-M2[1]*v[0]);return a//gcd(a,b,c)
U=True
for s in range(5,401):
    H=(s+1)//3; r=s-3*H
    if r==-1: a,v=H-1,(s-3,2)
    elif r==0: a,v=H-1,((0,2) if H%3!=1 else (2,2))
    else: a,v=H,(0,2)
    U&=c3((s,0),(a,2*H),v,4,s)==s*H
    m=s//2; U&=c3((2*m,0),(m-1,m+1),(0,2) if m%2==0 else (3,1),3,s)==m*(m+1)
print("Theorem 2 families for 5<=s<=400:",U)
