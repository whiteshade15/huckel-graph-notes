import numpy as np,sys,math,time
from F2 import F
rng=np.random.default_rng(int(sys.argv[3]));p,q=int(sys.argv[1]),int(sys.argv[2])
def f(B):
    c=B@B.T;np.fill_diagonal(c,0)
    if c.max()>1: return 9
    try:x=F(B)
    except Exception:return 9
    return 9 if x is None else x[0].min()
def mv(B):
    C=B.copy()
    for _ in range(rng.integers(1,4)):
        i,j=rng.integers(0,p),rng.integers(0,q)
        if C[i,j]: C[i,j]=0
        else:
            if C[i].sum()>=3: C[i,rng.choice(np.flatnonzero(C[i]))]=0
            if C[:,j].sum()>=3: C[rng.choice(np.flatnonzero(C[:,j])),j]=0
            C[i,j]=1
    return C
gb=9;t0=time.time();TT=105
while time.time()-t0<TT:
    B=np.zeros((p,q));B[range(min(p,q)),range(min(p,q))]=1
    e=f(B);N=25000
    for k in range(N):
        T=0.03*(1-k/N)**2+1e-5
        C=mv(B);g=f(C)
        if g<=e or (g<9 and rng.random()<math.exp((e-g)/T)): B,e=C,g
        if e<gb-1e-9: gb=e;best=B.copy()
        if time.time()-t0>TT: break
print(p,q,gb,F(best)[1],[(i,j) for i,j in zip(*map(lambda x:x.tolist(),np.nonzero(best)))])
