#!/usr/bin/env python3
"""1. Construction: order of e_1 in Z^k / M is s(s-1)^(k-1) (kernel of [M|e_1]), k<=12, s<=12.
2. Random test of the Lemma (parts a, b, c) on connected matrices, seed 1.
3. Signed example showing that the formula fails if negative entries are allowed."""
import random
from fractions import Fraction as F
from math import gcd
def det(M):
    M=[[F(x) for x in r] for r in M];n=len(M);d=F(1)
    for i in range(n):
        p=next((r for r in range(i,n) if M[r][i]),None)
        if p is None:return 0
        if p!=i:M[i],M[p]=M[p],M[i];d=-d
        d*=M[i][i]
        for r in range(i+1,n):
            if M[r][i]:
                f=M[r][i]/M[i][i]
                for c in range(i,n):M[r][c]-=f*M[i][c]
    return int(d)
def coef(cols):
    k=len(cols)-1
    d=[abs(det([[c[r] for c in cols[:i]+cols[i+1:]] for r in range(k)])) for i in range(k+1)]
    g=0
    for x in d:g=gcd(g,x)
    return [x//g for x in d]
ok=True
for k in range(1,13):
    for s in range(2,13):
        q=s-1;cols=[]
        for i in range(k-1):
            c=[0]*k;c[i]=q;c[i+1]=1;cols.append(c)
        c=[0]*k;c[-1]=s;cols.append(c);cols.append([1]+[0]*(k-1))
        ok&=coef(cols)==[s*q**(k-2-i) for i in range(k-1)]+[1]+[s*q**(k-1)]
print("construction",ok)
random.seed(1);N=0;bad=0;top={}
def connected(cols,n):
    par=list(range(n))
    def f(x):
        while par[x]!=x:x=par[x]
        return x
    for c in cols:
        S=[i for i in range(n) if c[i]]
        for a in S[1:]:par[f(a)]=f(S[0])
    return len({f(i) for i in range(n)})==1
for _ in range(400000):
    s=random.choice((3,3,3,4,4,5,6));q=s-1;n=random.randint(1,7);u=random.choice((0,0,1,1,2,3))
    if u>n:continue
    cols=[]
    for j in range(n-u):
        c=[0]*n;size=min(n,s,random.choice((2,2,2,2,3,3,4)))
        if size<2:break
        S=random.sample(range(n),size)
        for a in S:c[a]=1
        c[random.choice(S)]+=random.choice((s-size,s-size,s-size,max(0,s-size-1)))
        cols.append(c)
    if len(cols)<n-u or not connected(cols,n):continue
    deficient=any(sum(c)<s for c in cols)
    M=cols+[[int(i==r) for i in range(n)] for r in random.sample(range(n),u)]
    d=abs(det(M))
    if not d:continue
    N+=1;lam=(1-F(1,q))*(1+F(1,q**3))
    if u==0:b=F(q)**n*(1 if deficient else 1+F(1,q**3))
    elif u==1:b=F(q)**(n-1)*(lam if deficient else 1)
    else:b=lam*F(q)**(n-u)
    key=(min(u,2),deficient);top[key]=max(top.get(key,0),float(d/b));bad+=d>b
print("lemma: tested",N,"violations",bad,"max ratio",dict(sorted(top.items())))
c=coef([[2,1,0],[-1,2,0],[0,0,3],[1,0,1]])
print("signed k=3 s=3:",c,"> formula",3*2**2)
