import numpy as np, scipy.linalg as sl
rng=np.random.default_rng(3); n=3; cnt=0; bad=0; mn=9; ex=None
def Ip(C,tau,m,s):
    r=(s-1)%n; F=C[s,s]/m[s]; beta=C[s,r]/C[s,s]; sig=C[r,r]-C[s,r]**2/C[s,s]
    return (1-1/F)/tau[s] - 0.5*(m[s]/tau[s])*beta**2/sig
for t in range(300000):
    tau=np.exp(rng.uniform(-3,3,n)); g=rng.standard_normal(n)*np.exp(rng.uniform(-2,2,n)); m=np.exp(rng.uniform(-2,4,n))
    A=np.diag(-1/tau)
    for i in range(n): A[i,(i-1)%n]=g[i]
    if np.max(np.linalg.eigvals(A).real)>=0: continue
    C=sl.solve_continuous_lyapunov(A,-2*np.diag(m/tau))
    for s in range(n):
        v=Ip(C,tau,m,s)+Ip(C,tau,m,(s+1)%n); cnt+=1
        if v<0:
            bad+=1
            if v<mn: mn=v; ex=(tau,g,m,np.diag(C)/m)
print(cnt,bad,mn); print(ex)
