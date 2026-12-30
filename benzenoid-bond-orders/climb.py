# python3 climb.py min|max hmax seed seconds : heuristic search (simulated annealing), benzenoids without nonbonding orbital
import sys,random,math,time
import numpy as np
from extremes import graph
N=[(1,0),(0,1),(-1,1),(-1,0),(0,-1),(1,-1)]
def conn(S):
    S=set(S);s=[next(iter(S))];v=set(s)
    for h in s:
        for a,b in N:
            q=(h[0]+a,h[1]+b)
            if q in S and q not in v:v.add(q);s.append(q)
    return len(v)==len(S)
which=sys.argv[1];hm=int(sys.argv[2]);random.seed(int(sys.argv[3]));TT=float(sys.argv[4])
N0=N
def info2(S):
    A,Bb,B=graph(S)
    if B.shape[0]!=B.shape[1]: return None
    U,s,V=np.linalg.svd(B)
    if s[-1]<1e-7:return None
    M=np.where(B>0,U@V,np.nan);return np.nanmin(M) if which=='min' else -np.nanmax(M)
best=9;t0=time.time()
N_=[(1,0),(0,1),(-1,1),(-1,0),(0,-1),(1,-1)]
while time.time()-t0<TT:
    S=((0,0),(1,0));e=info2(S);n=4000
    for k in range(n):
        T=.02*(1-k/n)**2+1e-6;Q=set(S)
        for _ in range(random.randint(1,3)):
            if (random.random()<.5 or len(Q)>=hm) and len(Q)>2: Q.remove(random.choice(sorted(Q)))
            else:
                h=random.choice(sorted(Q));a=random.choice(N_);Q.add((h[0]+a[0],h[1]+a[1]))
        if len(Q)>hm or not conn(Q):continue
        g=info2(tuple(sorted(Q)))
        if g is None: continue
        if g<=e or random.random()<math.exp((e-g)/T):S,e=tuple(sorted(Q)),g
        if e<best-1e-9:best=e;bs=S
        if time.time()-t0>TT:break
print(which,hm,abs(best),len(bs),bs)
