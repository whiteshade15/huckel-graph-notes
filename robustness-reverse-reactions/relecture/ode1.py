import sys; sys.path.insert(0,sys.argv[1])
from a import *
rng=np.random.default_rng(3)
for m,k,eps,lams in [(2,1,1e-2,[2,5,40,300]),(1,2,1e-3,[3,20,60]),(3,2,1e-2,[3,50])]:
    s,f,J=rhs_factory(m,k,eps); M=m+k
    for lam in lams:
        T=lam;U=(M+1)*lam; ref=ss(m,k,eps,lam); res=[]
        for tr in range(2):
            # depart aleatoire dans la classe
            while True:
                w=rng.dirichlet(np.ones(M+2)*0.5)*T; used=sum((j)*w[1+j] for j in range(1,M+1))
                if used<U:break
            x=np.zeros(len(s)); x[0]=w[0];x[1]=w[1]; x[2+m:]=w[2:]; v=rng.dirichlet(np.ones(m))*(U-used)
            for j in range(m): x[2+j]=v[j]/(j+1)
            sol=solve_ivp(f,(0,1e6),x,method='Radau',jac=J,rtol=1e-7,atol=1e-11); res.append(sol.y[0,-1])
        print(m,k,eps,lam,'formule a=',mp.nstr(ref[0],10),'ODE',['%.8f'%r for r in res],flush=True)
