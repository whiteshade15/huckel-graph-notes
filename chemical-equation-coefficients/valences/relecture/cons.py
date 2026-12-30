# the explicit families, recomputed from the note's text; order via Smith-free method: order of v = lcm of denominators of M^{-1}v
from fractions import Fraction as F
from math import lcm, gcd
import random
def order(M,v):
    n=len(v);A=[[F(M[j][i]) for j in range(n)]+[F(v[i])] for i in range(n)]
    for i in range(n):
        p=next(r for r in range(i,n) if A[r][i]!=0);A[i],A[p]=A[p],A[i];d=A[i][i];A[i]=[x/d for x in A[i]]
        for r in range(n):
            if r!=i and A[r][i]!=0:
                f=A[r][i];A[r]=[x-f*y for x,y in zip(A[r],A[i])]
    return lcm(*[A[i][n].denominator for i in range(n)])
def ok(c,w,s):
    W=sum(a*b for a,b in zip(c,w));N=sum(c);return 2<=N<=s and W%2==0 and W>=2*(N-1) and 2*max(b for a,b in zip(c,w) if a)<=W
def e(k,d):
    v=[0]*k
    for i,x in d: v[i]+=x
    return v
random.seed(3);T={}
def chk(n,M,v,w,s,val):
    T.setdefault(n,[0,0]);T[n][0]+=1
    if not(all(ok(c,w,s) for c in M+[v]) and order(M,v)==val): T[n][1]+=1
for _ in range(6000):
    s=random.randint(3,16);q=s-1;k=random.randint(1,6);G=random.choice([6,40,1000])
    ev=lambda:2*random.randint(1,G); od=lambda:2*random.randint(1,G)+1
    w=sorted((ev() for _ in range(k)),reverse=True)
    if k==1: chk("1",[[s]],[q],w,s,s)
    else:
        w1=w[1:]+w[:1];ch=[e(k,[(i,q),(i+1,1)]) for i in range(k-2)]+[e(k,[(k-2,q)])]
        chk("1",ch+[e(k,[(k-1,s)])],e(k,[(0,1),(k-1,q)]),w1,s,s*q**(k-1))
        if s%2==0: chk("3even",ch+[e(k,[(k-1,s)])],e(k,[(0,2),(k-1,2)]),w[1:]+[od()],s,s*q**(k-1)//2)
        else:
            o=od();E=sorted((2*random.randint(1,(q*o)//2) for _ in range(k-1)),reverse=True)
            chk("3odd",[e(k,[(i,q),(i+1,1)]) for i in range(k-1)]+[e(k,[(k-1,s)])],e(k,[(0,2)]),[o]+E,s,s*q**(k-1)//2)
            # reviewer's improvement: largest even L unconstrained, s>=5
            if s>=5:
                L=2*random.randint(1,100000); 
                # rows O,E1..E_{k-2},L
                ch2=[e(k,[(i,q),(i+1,1)]) for i in range(k-2)]+[e(k,[(k-2,q)]),e(k,[(k-1,s)])]
                chk("improved",ch2,e(k,[(0,2),(k-1,2)]),[o]+E[:k-2]+[L],s,s*q**(k-1)//2)
    if s>=4:
        sp=s-s%2;qp=sp-1;wo=sorted((od() for _ in range(k)),reverse=True)
        chk("4",[e(k,[(i,qp),(i+1,1)]) for i in range(k-1)]+[e(k,[(k-1,sp)])],e(k,[(0,2)]),wo,s,sp*qp**(k-1)//2)
print("name [tests, failures]",T)
def hd(a,b): return abs(a[0]*b[1]-a[1]*b[0])
bad=0
for s in range(5,3001):
    h=(s+1)//3
    if s==3*h+1:a,v=h,(0,2)
    elif s==3*h: a,v=h-1,((2,2) if h%3==1 else (0,2))
    else:a,v=h-1,(s-3,2)
    M=[(s,0),(a,2*h)];D=hd(*M);g=gcd(D,hd(M[0],v),hd(M[1],v))
    if not(all(ok(c,(4,1),s) for c in M+[v]) and D//g==s*h):bad+=1
    m=s//2;M=[(2*m,0),(m-1,m+1)];v=(3,1) if m%2 else (0,2);D=hd(*M);g=gcd(D,hd(M[0],v),hd(M[1],v))
    if not(all(ok(c,(3,1),s) for c in M+[v]) and D//g==m*(m+1)):bad+=1
print("Thm 2 families 5..3000 failures",bad)
