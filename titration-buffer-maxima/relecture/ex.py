# comptage exact : racines positives distinctes (Sturm entier) et changements de signe (multiplicite impaire)
import sys,random,glob
from math import gcd
from fractions import Fraction as Fr
def tr(p):
    while p and p[-1]==0:p.pop()
    return p
def prim(p):
    g=0
    for c in p:g=gcd(g,c)
    return [c//g for c in p] if g>1 else p
def mul(a,b):
    if not a or not b:return []
    r=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        if x:
            for j,y in enumerate(b):r[i+j]+=x*y
    return r
def add(a,b,c=1):
    n=max(len(a),len(b));return tr([(a[i] if i<len(a) else 0)+c*(b[i] if i<len(b) else 0) for i in range(n)])
def th(p):return tr([i*c for i,c in enumerate(p)])
def sprem(a,b): # reste signe positif
    a=a[:];lb=b[-1];s=1 if lb>0 else -1
    while len(a)>=len(b):
        la=a[-1];k=len(a)-len(b)
        a=[x*abs(lb) for x in a]
        for i,y in enumerate(b):a[i+k]-=la*s*y
        assert a[-1]==0;tr(a)
        if not a:break
    return prim(a) if a else a
def pos(p):
    "nb racines >0 distinctes, pgcd"
    p=tr(p[:]);i=0
    while p[i]==0:i+=1
    p=prim(p[i:]);
    if len(p)==1:return 0,[1]
    d=prim(tr([i*c for i,c in enumerate(p)][1:]));S=[p,d]
    while True:
        r=sprem(S[-2],S[-1])
        if not r:break
        S.append([-x for x in r])
    def V(v):
        v=[x for x in v if x];return sum(1 for a,b in zip(v,v[1:]) if (a>0)!=(b>0))
    return V([q[0] for q in S])-V([q[-1] for q in S]),S[-1]
def changes(p):
    n,g=pos(p)
    if len(g)==1:return n
    # multiplicites : N(p)-N(g1)+N(g2)-... = nb racines de multiplicite impaire
    tot=n;s=-1
    while len(g)>1:
        n,g=pos(g);tot+=s*n;s=-s
    return tot
def build(sp):
    "sp=[(a,f)] entiers -> Q,Pi"
    Pi=[1]
    for a,f in sp:Pi=mul(Pi,a)
    Q=[]
    for j,(a,f) in enumerate(sp):
        t=[x*y for x,y in zip(a,f)]
        for l,(b,_) in enumerate(sp):
            if l!=j:t=mul(t,b)
        Q=add(Q,t)
    return Q,Pi
def ders(Q,Pi,K):
    R=[Q];tP=th(Pi)
    for l in range(K):R.append(add(mul(th(R[-1]),Pi),mul(R[-1],tP),-(l+1)))
    return R
def water(R2,Pi,A,B): # numerateur de S''+A x - B/x, fois x Pi^3
    P3=mul(Pi,mul(Pi,Pi));return add([0]+R2,mul([-B,0,A],P3))
