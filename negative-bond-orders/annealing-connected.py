# recuit connexe, compile par numpy ; objectif min p ; connexite exigee
import numpy as np,sys,math,time
from scipy.sparse.csgraph import connected_components
from scipy.sparse import csr_matrix
rng=np.random.default_rng(int(sys.argv[2]));m=int(sys.argv[1]);TT=float(sys.argv[3])
def comp(B):
    v=np.zeros(m,bool);v[0]=1
    while 1:
        w=(B@((v@B)>0))>0
        w|=v
        if (w==v).all(): return v.all()
        v=w
def f(B):
    if not comp(B): return 9
    U,s,V=np.linalg.svd(B)
    return 9 if s[-1]<1e-6 else np.where(B>0,U@V,9).min()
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
gb=9;t0=time.time()
while time.time()-t0<TT:
    B=np.eye(m)+np.diag(np.ones(m-1),1);e=f(B);N=20000
    for k in range(N):
        T=0.03*(1-k/N)**2+1e-5
        C=mv(B);g=f(C)
        if g<=e or (g<9 and rng.random()<math.exp((e-g)/T)): B,e=C,g
        if e<gb-1e-9: gb=e;best=B.copy()
        if time.time()-t0>TT: break
print(m,gb,[(i,j) for i,j in zip(*map(lambda x:x.tolist(),np.nonzero(best)))])
