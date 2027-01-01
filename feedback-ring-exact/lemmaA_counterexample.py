import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sla
n=3
tau=np.array([18.875,0.131,1.431]); g=np.array([0.075,-0.874,1.868]); m=np.array([8.34,4.46,4.63])
import sys
# recover exact LNA-parameter m used: rerun from printed rounding is approximate; fine for a certificate (exact model is what it is)
import sys
Ns=tuple(int(v) for v in sys.argv[1:4])
S_=int(np.prod(Ns)); idx=np.arange(S_); x=np.array(np.unravel_index(idx,Ns))
f=[np.maximum(0,m[i]/tau[i]+g[i]*(x[(i-1)%n]-m[(i-1)%n])) for i in range(n)]
strides=[int(np.prod(Ns[i+1:])) for i in range(n)]
rows=[];cols=[];vals=[]
for i in range(n):
    ok=x[i]<Ns[i]-1; rows.append(idx[ok]+strides[i]);cols.append(idx[ok]);vals.append(f[i][ok])
    ok=x[i]>0; rows.append(idx[ok]-strides[i]);cols.append(idx[ok]);vals.append(x[i][ok]/tau[i])
r=np.concatenate(rows);c=np.concatenate(cols);v=np.concatenate(vals); out=np.bincount(c,v,S_)
Q=sp.csr_matrix((np.concatenate([v,-out]),(np.concatenate([r,idx]),np.concatenate([c,idx]))),shape=(S_,S_))
Q=sp.vstack([sp.csr_matrix(np.ones((1,S_))),Q[1:,:]]).tocsc(); b=np.zeros(S_);b[0]=1
P=np.clip(sla.spsolve(Q,b),0,None); P/=P.sum(); Pr=P.reshape(Ns)
mm=np.array([(P*x[i]).sum() for i in range(n)]); vv=np.array([(P*x[i]**2).sum() for i in range(n)])-mm**2; F=vv/mm
print("F",F,"means",mm,"edge",sum(P[x[i]>=Ns[i]-2].sum() for i in range(n)), "min P",P.min())
def contrib(s,U):
    # x_s-jump contribution to d/dt I(x_s ; x_U), U tuple of axes
    keep=[s]+list(U); drop=tuple(k for k in range(n) if k not in keep)
    fr=f[s].reshape(Ns)
    Pm=np.moveaxis(Pr.sum(axis=drop,keepdims=True) if drop else Pr, keep, list(range(len(keep)))) if False else None
    Pk=Pr.sum(axis=drop) if drop else Pr; Wk=(Pr*fr).sum(axis=drop) if drop else Pr*fr
    order=sorted(keep); pos=order.index(s)
    Pk=np.moveaxis(Pk,pos,0); Wk=np.moveaxis(Wk,pos,0)
    Wk=Wk.copy(); Wk[-1]=0
    dp=-Wk.copy(); dp[1:]+=Wk[:-1]
    D=(np.arange(Pk.shape[0])/tau[s]).reshape([-1]+[1]*(Pk.ndim-1))*Pk; dp[:-1]+=D[1:]; dp-=D
    ps=Pk.sum(axis=tuple(range(1,Pk.ndim)),keepdims=True); pu=Pk.sum(axis=0,keepdims=True)
    with np.errstate(all='ignore'): L=np.where(Pk>1e-300,np.log(Pk/(ps*pu)),0)
    return (dp*L).sum()
l02=contrib(0,(2,)); l012=contrib(0,(1,2)); l10=contrib(1,(0,)); l102=contrib(1,(0,2)); l01=contrib(0,(1,))
print("balance check l0(1)+l1(0) =",l01+l10)
print("Hilfinger gaps:",F[0]-1-tau[0]*l02, F[0]-1-tau[0]*l012, F[1]-1-tau[1]*l10, F[1]-1-tau[1]*l102)
print("lemma A gap:",F[0]-1-tau[0]*l01)
best=max(l02,l012)+max(l10,l102)
print("best info bound for pair (0,1): (F0-1)/tau0+(F1-1)/tau1 >=",best," actual:",(F[0]-1)/tau[0]+(F[1]-1)/tau[1])
