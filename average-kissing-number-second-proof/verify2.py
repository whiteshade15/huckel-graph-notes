#!/usr/bin/env python3
"""Program 2: rebuilds explicit packings from the definitions and tests ALL pairs in exact integer arithmetic (numpy only).
Shares no code with program 1. A number a+b*tau is stored as two int64. A ball (y, alpha*s) is stored as (2y, 2s)."""
import sys,time,itertools,numpy as np
def mul(a,b):  # tau^2=tau+1, last axis (a,b)
    x=a[...,1]*b[...,1];return np.stack([a[...,0]*b[...,0]+x,a[...,0]*b[...,1]+a[...,1]*b[...,0]+x],-1)
Z=lambda a,b=0:np.array([a,b],dtype=np.int64)
one,tau,ti,o=Z(1),Z(0,1),Z(-1,1),Z(0)
V2=[]                                    # doubled 600-cell vertices
for i in range(4):
    for s in (2,-2):r=[o]*4;r[i]=Z(s);V2.append(r)
for s in itertools.product((1,-1),repeat=4):V2.append([Z(x) for x in s])
even=[p for p in itertools.permutations(range(4)) if np.linalg.det(np.eye(4)[list(p)])>0]
for p in even:
    for s in itertools.product((1,-1),repeat=3):
        c=[tau*s[0],one*s[1],ti*s[2],o];V2.append([c[j] for j in p])
V2=np.array(V2);assert len({v.tobytes() for v in V2})==120
f=lambda z:z[...,0]+z[...,1]*(1+5**.5)/2
d=np.rint(1000*np.einsum('aic,bic->ab',f(V2)[...,None],f(V2)[...,None])/4)
near=(d==809);half=(d==500)
# balls: doubled vector (2*2tau u, 2*1)
B=np.zeros((120,5,2),dtype=np.int64);B[:,:4]=2*mul(tau,V2);B[:,4]=Z(2)
def refl(X,v):       # reflection s_v on doubled vectors
    w=V2[v];yv=mul(X[:,:4],w[None]).sum(1);assert (yv%2==0).all();yv//=2      # 2y.v
    al2=Z(3,4);tp=Z(2,1);co=-2*mul(tp,yv)+2*mul(al2,X[:,4])                      # multiple of v
    Y=X.copy();t=mul(co[:,None],w[None]);assert (t%2==0).all();Y[:,:4]+=t//2
    Y[:,4]+=-2*yv+2*mul(Z(1,1),X[:,4]);return Y
def act(word,X):
    for v in reversed(word):X=refl(X,v)
    return X
def key(word):return act(word,B[24:]).tobytes()   # an atom, with its labelling, determines the group element
def build(S):
    """S: dict key->word. returns list of balls, a, f, r"""
    balls={};fac=0
    for k,w in S.items():
        X=act(w,B)
        for u in range(24,120):balls[X[u].tobytes()]=X[u]
        for v in range(24):
            if key(w+(v,)) in S:fac+=1
            else:
                b=X[v].tobytes();balls[b]=X[v]          # equal vectors are stored once; n is compared with the formula
    r=0
    for k,w in S.items():
        for i in range(24):
            for j in range(i):
                if half[i,j]:
                    ok=True;z=w
                    for t in range(9):
                        z=z+((i,j)[t%2],)
                        if key(z) not in S:ok=False;break
                    r+=ok
    return np.array(list(balls.values())),len(S),fac//2,r//10
def check(X,ch=1500):
    n=len(X);E=0;bad=0;Y=X[:,:4];a,b=Y[...,0].astype(float),Y[...,1].astype(float);phi=(1+5**.5)/2
    assert np.abs(X).max()<2**24
    s0,s1=X[:,4,0].astype(float),X[:,4,1].astype(float)
    # exact: 4<x,y> = P+Q tau ; all integers below 2^53 so float64 matrix products are exact
    for i in range(0,n,ch):
        A,Bq=a[i:i+ch],b[i:i+ch];bb=Bq@b[i:].T
        P=A@a[i:].T+bb;Q=A@b[i:].T+Bq@a[i:].T+bb
        t=np.outer(s1[i:i+ch],s1[i:]);p=np.outer(s0[i:i+ch],s0[i:])+t;q=np.outer(s0[i:i+ch],s1[i:])+np.outer(s1[i:i+ch],s0[i:])+t
        P-=3*p+4*q;Q-=4*p+7*q            # (p+q tau)(3+4tau)
        assert max(np.abs(P).max(),np.abs(Q).max(),np.abs(p).max()*8,np.abs(q).max()*11)<2**50
        P+=4;touch=(P==0)&(Q==0);m=np.triu(np.ones(P.shape,bool),1)
        val=P+Q*phi                       # 4(<x,y>+1); sign by float is safe if |val| > error bound
        # nonzero integers P+Q tau : |P+Q tau|*|P+Q tau'|>=1, decide the small ones exactly
        small=(np.abs(val)<1e-1)&~touch&m
        pos=(val>0)&~touch&m&~small
        for u,w in zip(*np.nonzero(small)):
            P1,Q1=int(P[u,w]),int(Q[u,w]);c=2*P1+Q1    # sign of c+Q1*sqrt5
            sg=(c>0)-(c<0) if c*c>5*Q1*Q1 else (Q1>0)-(Q1<0);bad+=sg>0
        E+=int((touch&m).sum());bad+=int(pos.sum())
    return n,E,bad
def Sset(words):return {key(w):w for w in words}
v1,v2,v3=0,8,9                    # (1,0,0,0),(1,1,1,1)/2,(1,1,1,-1)/2
assert half[v1,v2] and half[v1,v3] and half[v2,v3]
def ringwords(w,i,j,L=10):
    out=[w];
    for t in range(L-1):out.append(out[-1]+((i,j)[t%2],))
    return out
def Pk(k):
    S=Sset(ringwords((),v1,v2))
    for _ in range(k):
        for w in list(S.values()):
            for i,j in ((v1,v2),(v1,v3),(v2,v3)):S.update(Sset(ringwords(w,i,j)))
    return S
if __name__=='__main__':
    t0=time.time();which=sys.argv[1]
    if which=='sector':jobs=[(f'{L} atoms of a ring',Sset(ringwords((),v1,v2,L))) for L in range(1,11)]
    elif which=='corona':
        S=Sset([()])
        for i in range(24):
            for j in range(i):
                if half[i,j]:S.update(Sset(ringwords((),i,j)))
        jobs=[('corona',S)]
    else:jobs=[('P'+which,Pk(int(which)))]
    for name,S in jobs:
        X,a,fa,r=build(S);n,E,bad=check(X)
        pos=bool(f(X[:,4]).min()>0.5)     # all fifth coordinates positive: no two balls cover S^3
        print(f'{name}: atoms {a} facets {fa} rings {r} | n={n} E={E} overlapping={bad} x5>0:{pos} 2E/n={2*E/n:.9f} | formula n={106*a-11*r+14} E={666*a-51*r+54} | {time.time()-t0:.0f}s',flush=True)
