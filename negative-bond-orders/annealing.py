# recuit : bipartite deg<=3, min bond order of edge
import numpy as np,sys,math
rng=np.random.default_rng(int(sys.argv[2]));m=int(sys.argv[1])
def f(B):
    try: U,s,V=np.linalg.svd(B)
    except Exception: return 9
    if s[-1]<1e-6: return 9
    return np.where(B>0,U@V,9).min()
def mv(B):
    C=B.copy()
    for _ in range(rng.integers(1,4)):
        i,j=rng.integers(0,m,2)
        if C[i,j]: C[i,j]=0
        else:
            if C[i].sum()>=3: C[i,rng.choice(np.flatnonzero(C[i]))]=0
            if C[:,j].sum()>=3: C[rng.choice(np.flatnonzero(C[:,j])),j]=0
            C[i,j]=1
    return C
gb=9
import time;t0=time.time()
while time.time()-t0<110:
    B=np.eye(m);
    e=f(B);N=12000
    for k in range(N):
        T=0.05*(1-k/N)**2+1e-5
        C=mv(B);g=f(C)
        if g<=e or (g<9 and rng.random()<math.exp((e-g)/T)): B,e=C,g
        if e<gb-1e-9: gb=e;best=B.copy()
        if time.time()-t0>110: break
print(m,gb,[(i,j) for i,j in zip(*map(lambda x:x.tolist(),np.nonzero(best)))])
