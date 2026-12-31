import itertools, math
import numpy as np
from math import comb, log2
exK23={3:3,4:6,5:7,6:10,7:12,8:16,9:19,10:22,11:25,12:30}
W90={3:3,4:5,5:8,6:12,7:14,8:17,9:20,10:24,11:26,12:29}
def Ems(ms):
    N=sum(ms); return sum(m*log2(m) for m in ms)/N
def vstar(N,q): return [q]*(N//q)+([N%q] if N%q else [])
phi=(1+5**.5)/2
ico=[(0,s1,s2*phi) for s1 in (1,-1) for s2 in (1,-1)]+[(s1,s2*phi,0) for s1 in (1,-1) for s2 in (1,-1)]+[(s2*phi,0,s1) for s1 in (1,-1) for s2 in (1,-1)]
dode=list(itertools.product((-1,1),repeat=3))+[p for s1 in (1,-1) for s2 in (1,-1) for p in [(0,s1/phi,s2*phi),(s1/phi,s2*phi,0),(s2*phi,0,s1/phi)]]
cubo=[p for p in itertools.product((-1,0,1),repeat=3) if sum(map(abs,p))==2]
cubocta=[tuple(x/math.sqrt(3) for x in p) for p in itertools.product((-1,1),repeat=3)]+[p for p in itertools.product((-1,0,1),repeat=3) if sum(map(abs,p))==1]
def norm(P): return np.array([np.array(p)/np.linalg.norm(p) for p in P])
def mult(X):
    G=np.clip(X@X.T,-1,1); k=len(X); vals=sorted(G[i,j] for i in range(k) for j in range(i+1,k))
    ms=[];prev=None
    for v in vals:
        if prev is not None and abs(v-prev)<1e-9: ms[-1]+=1
        else: ms.append(1)
        prev=v
    return sorted(ms,reverse=True)
best={}
for name,P in [("ico",ico),("dode",dode),("cubo",cubo),("cube+octa",cubocta)]:
    X=norm(P)
    for k in range(3,min(13,len(X)+1)):
        for S in itertools.combinations(range(len(X)),k):
            ms=mult(X[list(S)]); e=Ems(ms)
            if e>best.get(k,(-1,))[0]+1e-12: best[k]=(e,name,ms,S)
for k in range(3,13):
    cap=max(exK23[k],W90[k],k//2); N=comb(k,2)
    print(k,"cap",cap,"upper",round(Ems(vstar(N,cap)),4),vstar(N,cap),"| best found",round(best[k][0],4),best[k][1],best[k][2])
