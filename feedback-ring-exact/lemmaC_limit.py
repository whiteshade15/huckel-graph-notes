import numpy as np, sys, scipy.linalg as sl
exec(open('lemmaC_exact.py').read().split('if __name__')[0])
tau=np.array([1.5,0.8,1.2]); g=np.array([-0.5,0.4,0.6])
A=np.diag(-1/tau)
for i in range(n): A[i,(i-1)%n]=g[i]
lam=float(sys.argv[1]); m=np.array([3.0,2.0,3.0])*lam
C=sl.solve_continuous_lyapunov(A,-2*np.diag(m/tau))
pred=[]
for s in range(n):
    r=(s-1)%n; F=C[s,s]/m[s]; beta=C[s,r]/C[s,s]; sig=C[r,r]-C[s,r]**2/C[s,s]; pred.append((1-1/F)-0.5*m[s]*beta**2/sig)
Ns=tuple(int(np.ceil(m[i]+8*np.sqrt(2*m[i])+6)) for i in range(n))
Pr,f=exactP(tau,g,m,Ns); Fe,mu=moments(Pr)
Ip=np.array([Iplus(Pr,f,s) for s in range(n)])
minrate=min((m[i]/tau[i]-abs(g[i])*4*np.sqrt(C[(i-1)%n,(i-1)%n])) for i in range(n))
print(lam,Ns,"exact F",np.round(Fe,4),"LNA F",np.round(np.diag(C)/m,4),"exact tau*I+",np.round(Ip*tau,4),"LNA pred",np.round(pred,4),"min rate at 4sd %.2f"%minrate,flush=True)
