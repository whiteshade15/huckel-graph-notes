# Lemma C at extreme time-scale separation: LNA-minimise J, then exact check.
import numpy as np, scipy.linalg as sl, scipy.optimize as so, sys
sys.path.insert(0,'.'); from lemmaC_exact import exactP, Iplus, moments
n=3
def build(th,mlo,mhi):
    tau=np.exp(np.clip(th[:3],np.log(0.05),np.log(20))); g=np.clip(th[3:6],-20,20)
    m=np.clip(th[6:9],mlo,mhi); return tau,g,m
def lnaJ(tau,g,m,s):
    A=np.diag(-1/tau)
    for i in range(n): A[i,(i-1)%n]=g[i]
    if np.max(np.linalg.eigvals(A).real)>=-1e-9: return 10.,None
    C=sl.solve_continuous_lyapunov(A,-2*np.diag(m/tau))
    # also require f>=0 over +-3 sd (truncation of max(0,.) inactive)
    for i in range(n):
        r=(i-1)%n
        if m[i]/tau[i]-abs(g[i])*3*np.sqrt(C[r,r])<0: return 5.,None
    v=[]
    for k in (s,(s+1)%n):
        r=(k-1)%n; F=C[k,k]/m[k]; b=C[k,r]/C[k,k]; sig=C[r,r]-C[k,r]**2/C[k,k]
        v.append((1-1/F)/tau[k]-0.5*(m[k]/tau[k])*b*b/sig)
    d=abs(v[0])+abs(v[1]); return (v[0]+v[1])/d if d>1e-9 else 1., np.diag(C)
def exactJ(tau,g,m,s,cap=45):
    A=np.diag(-1/tau)
    for i in range(n): A[i,(i-1)%n]=g[i]
    C=sl.solve_continuous_lyapunov(A,-2*np.diag(m/tau))
    Ns=tuple(int(min(cap,np.ceil(m[i]+8*np.sqrt(C[i,i])+6))) for i in range(n))
    P,f=exactP(tau,g,m,Ns); F,mu=moments(P)
    edge=max(P.sum(axis=tuple(k for k in range(n) if k!=i))[-3:].sum() for i in range(n))
    Ip=[Iplus(P,f,k) for k in (s,(s+1)%n)]
    return (Ip[0]+Ip[1])/(abs(Ip[0])+abs(Ip[1])),Ip,F,edge,Ns
if __name__=="__main__":
    seed=int(sys.argv[1]); mlo,mhi=float(sys.argv[2]),float(sys.argv[3]); runs=int(sys.argv[4])
    rng=np.random.default_rng(seed)
    for it in range(runs):
        s=int(rng.integers(3))
        th=np.concatenate([rng.uniform(np.log(0.05),np.log(20),3),rng.standard_normal(3)*np.exp(rng.uniform(-2,2,3)),rng.uniform(mlo,mhi,3)])
        if lnaJ(*build(th,mlo,mhi),s)[0]>=5: continue
        r=so.minimize(lambda t:lnaJ(*build(t,mlo,mhi),s)[0],th,method='Nelder-Mead',options=dict(maxiter=3000))
        tau,g,m=build(r.x,mlo,mhi)
        if r.fun>0.5: continue
        J,Ip,F,edge,Ns=exactJ(tau,g,m,s)
        print("s %d lnaJ %.4f exactJ %+.4f Ip %s F %s tau %s g %s m %s edge %.0e Ns %s"%(s,r.fun,J,np.round(Ip,5),np.round(F,4),np.round(tau,3),np.round(g,3),np.round(m,2),edge,Ns),flush=True)
