import numpy as np, scipy.linalg as sl, scipy.sparse as sp, scipy.sparse.linalg as sla, sys
n=3
def lrate(S,A,d,s,u):
    M=np.zeros((n,n)); M[s,:]+=A[s,:]@S; M[:,s]+=S@A[s,:]; M[s,s]+=2*d[s]
    a,b,c=S[s,s],S[u,u],S[s,u]; den=a*b-c*c; da,dc=M[s,s],M[s,u]
    return 0.5*(da/a-(b*da-2*c*dc)/den)
def exactP(tau,g,m,Ns):
    S_=int(np.prod(Ns)); idx=np.arange(S_); x=np.array(np.unravel_index(idx,Ns))
    f=[np.maximum(0,m[i]/tau[i]+g[i]*(np.arange(Ns[(i-1)%n])-m[(i-1)%n])) for i in range(n)]
    strides=[int(np.prod(Ns[i+1:])) for i in range(n)]
    rows=[];cols=[];vals=[]
    for i in range(n):
        ok=x[i]<Ns[i]-1; rows.append(idx[ok]+strides[i]);cols.append(idx[ok]);vals.append(f[i][x[(i-1)%n]][ok])
        ok=x[i]>0; rows.append(idx[ok]-strides[i]);cols.append(idx[ok]);vals.append(x[i][ok]/tau[i])
    r=np.concatenate(rows);c=np.concatenate(cols);v=np.concatenate(vals); out=np.bincount(c,v,S_)
    Q=sp.csr_matrix((np.concatenate([v,-out]),(np.concatenate([r,idx]),np.concatenate([c,idx]))),shape=(S_,S_))
    Q=sp.vstack([sp.csr_matrix(np.ones((1,S_))),Q[1:,:]]).tocsc(); b=np.zeros(S_);b[0]=1
    P=np.clip(sla.spsolve(Q,b,permc_spec='MMD_AT_PLUS_A'),0,None); P/=P.sum(); return P.reshape(Ns),f
def Iplus(Pr,f,s):
    r=(s-1)%n; o=(s+1)%n
    Psr=np.moveaxis(Pr.sum(axis=o),[s if s<o else s-1, r if r<o else r-1],[0,1]) if True else None
    # build p(a,u) with a=x_s, u=x_r
    Pk=Pr.sum(axis=o); axes=[k for k in range(n) if k!=o]
    Pk=np.moveaxis(Pk,axes.index(s),0)   # now (x_s, x_r)
    pa=Pk.sum(1); q=np.where(pa[:,None]>0,Pk/np.where(pa[:,None]>0,pa[:,None],1),0)
    fu=f[s][:Pk.shape[1]]
    with np.errstate(all='ignore'):
        L=np.where((q[1:]>0)&(q[:-1]>0),np.log(q[1:]/q[:-1]),0)
    return (fu[None,:]*Pk[:-1]*L).sum()
def moments(Pr):
    F=[];mu=[]
    for i in range(n):
        pi=Pr.sum(axis=tuple(k for k in range(n) if k!=i)); x=np.arange(len(pi)); m_=(x*pi).sum(); mu.append(m_); F.append(((x*x*pi).sum()-m_**2)/m_)
    return np.array(F),np.array(mu)
if __name__=="__main__":
    rng=np.random.default_rng(int(sys.argv[1])); res=[]
    tried=0
    while tried<int(sys.argv[2]):
        tau=np.exp(rng.uniform(-3,3,n)); g=rng.standard_normal(n)*np.exp(rng.uniform(-2,1,n))
        m=np.exp(rng.uniform(0,np.log(8),n))
        A=np.diag(-1/tau)
        for i in range(n): A[i,(i-1)%n]=g[i]
        if np.max(np.linalg.eigvals(A).real)>=0 or np.prod(g)>=0: continue
        d=m/tau; S=sl.solve_continuous_lyapunov(A,-2*np.diag(d)); Fl=np.diag(S)/m; sd=np.sqrt(np.diag(S))
        if not all(m+5*sd<30): continue
        # prefer hard cases: some component sub-Poisson in LNA
        if Fl.min()>0.97 and rng.random()<0.8: continue
        tried+=1
        Ns=tuple(int(min(36,np.ceil(m[i]+7*np.sqrt(max(Fl[i],1)*m[i])+5))) for i in range(n))
        Pr,f=exactP(tau,g,m,Ns); F,mu=moments(Pr)
        edge=sum(Pr.sum(axis=tuple(k for k in range(n) if k!=i))[-2:].sum() for i in range(n))
        Ip=[Iplus(Pr,f,s) for s in range(n)]
        for s in range(n):
            t=(s+1)%n; C=Ip[s]+Ip[t]; pair=(F[s]-1)/tau[s]+(F[t]-1)/tau[t]
            chk=[(F[k]-1)/tau[k]-Ip[k] for k in (s,t)]
            print("%+.5f pair %+.5f hilf+ %+.2e %+.2e F %s tau %s edge %.0e"%(C,pair,chk[0],chk[1],np.round(F,3),np.round(tau,3),edge),flush=True)
