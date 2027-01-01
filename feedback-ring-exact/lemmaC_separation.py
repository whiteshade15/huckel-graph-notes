# Direct exact minimisation of J = (I+_s+I+_t)/(|I+_s|+|I+_t|) with one fast species (tau ratio up to 400)
import numpy as np, scipy.optimize as so, sys
sys.path.insert(0,'.'); from lemmaC_sep_common import exactJ
n=3
def unpack(th,fast,mlo,mhi):
    tau=np.exp(np.clip(th[:3],np.log(0.05),np.log(20))); tau[fast]=0.05
    g=np.clip(th[3:6],-3,3); m=np.clip(th[6:9],mlo,mhi); return tau,g,m
def obj(th,fast,s,mlo,mhi,log):
    tau,g,m=unpack(th,fast,mlo,mhi)
    A=np.diag(-1/tau)
    for i in range(n): A[i,(i-1)%n]=g[i]
    if np.max(np.linalg.eigvals(A).real)>=-1e-6 or np.prod(g)>=0: return 2.
    try: J,Ip,F,edge,Ns=exactJ(tau,g,m,s,cap=30)
    except Exception: return 2.
    if edge>1e-5 or not np.isfinite(J): return 2.
    if abs(Ip[0])+abs(Ip[1])<1e-4: return 1.
    log.append((J,Ip,F,tau,g,m,edge)); return J
seed=int(sys.argv[1]); mlo,mhi=float(sys.argv[2]),float(sys.argv[3]); rng=np.random.default_rng(seed); best=9
for it in range(int(sys.argv[4])):
    fast=int(rng.integers(3)); s=int(rng.integers(3))
    th=np.concatenate([rng.uniform(np.log(0.5),np.log(20),3),rng.uniform(-1.5,1.5,3),rng.uniform(mlo,mhi,3)])
    log=[]
    if obj(th,fast,s,mlo,mhi,log)>=1: continue
    so.minimize(obj,th,args=(fast,s,mlo,mhi,log),method='Nelder-Mead',options=dict(maxfev=80))
    J,Ip,F,tau,g,m,edge=min(log,key=lambda z:z[0])
    best=min(best,J)
    print("it %d fast %d s %d J %+.4f Ip %s F %s tau %s g %s m %s edge %.0e | best %+.4f"%(it,fast,s,J,np.round(Ip,5),np.round(F,4),np.round(tau,3),np.round(g,3),np.round(m,2),edge,best),flush=True)
