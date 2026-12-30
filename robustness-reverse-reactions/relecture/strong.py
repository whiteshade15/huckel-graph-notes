# reseau: B->A, A+B->2B, A+Y<=>E, B+Y<=>C1, C1+Y<=>C2, C2+Y<=>C3 (constantes 1) ; completion eps
import numpy as np
from scipy.integrate import solve_ivp
import mpmath as mp, sympy as sp
n=7 # A B Y E C1 C2 C3
def R(e): 
    L=[]
    def r(a,b,k): L.append((a,b,k))
    A,B,Y,E,C1,C2,C3=range(7)
    r([B],[A],1); r([A],[B],e); r([A,B],[B,B],1); r([B,B],[A,B],e)
    for l,p in (([A,Y],[E]),([B,Y],[C1]),([C1,Y],[C2]),([C2,Y],[C3])): r(l,p,1); r(p,l,1)
    return L
def vec(l): v=np.zeros(n,int); [v.__setitem__(i,v[i]+1) for i in l]; return v
def ff(e):
    L=R(e); E=np.array([vec(a) for a,b,k in L]); D=np.array([vec(b)-vec(a) for a,b,k in L]); K=np.array([k for *_,k in L],float)
    f=lambda t,x:D.T@(K*np.prod(np.power(x,E),axis=1))
    def J(t,x):
        M=np.zeros((len(L),n))
        for r in range(len(L)):
            for i in range(n):
                if E[r,i]:
                    F=E[r].copy();F[i]-=1; M[r,i]=K[r]*E[r,i]*np.prod(np.power(x,F))
        return D.T@M
    return f,J,D
W=np.array([[1,1,0,1,1,1,1],[0,0,1,1,1,2,3]])
f0,J0,D=ff(0.)
print('rang',np.linalg.matrix_rank(D),'deficience',(4+8)-(2+4)-np.linalg.matrix_rank(D))
def red(J): # restriction a S
    Q=np.linalg.svd(D.T.astype(float))[0][:,:5]; return np.linalg.eigvals(Q.T@J@Q)
def st(b,y,a=1.): return np.array([a,b,y,a*y,b*y,b*y**2,b*y**3])
# etats eps=0 : a=1
def interior(T,U):
    p=np.poly1d([-2,U]); S=np.poly1d([1,1,1,1]); q=np.poly1d([-1,T-1]); S1=np.poly1d([3,2,1,0])
    r=(p*S-q*S1).r; out=[]
    for y in r:
        if abs(y.imag)<1e-9 and y.real>0:
            y=y.real; b=(T-1-y)/(1+y+y*y+y**3)
            if b>0: out.append((b,y))
    return out
def aend(T,U): d=U-T; B=1+d; return (-B+np.sqrt(B*B+4*T))/2
if __name__=='__main__':
    for T,U in [(18,38),(18,37),(18,39),(18,40),(30,65),(30,70),(40,90),(40,100)]:
        o=[]
        for b,y in interior(T,U):
            o.append((round(b,4),round(y,4),'max Re vp=%.4g'%red(J0(0,st(b,y))).real.max()))
        a=aend(T,U); y=U-T+a; x=st(0,y,a); print(T,U,'a_bord=%.5f'%a,'max Re vp bord=%.4g'%red(J0(0,x)).real.max(),'| etats a=1:',o)
    rng=np.random.default_rng(0)
    for T,U in [(18,38),(40,90)]:
      for e in (1e-2,1e-3,1e-4):
        f,J,_=ff(e); ends={}
        starts=[st(b,y)*1.0 for b,y in interior(T,U)]
        for tr in range(24):
            while 1:
                w=rng.dirichlet([.5]*6)*T; u=U-w@np.array([0,0,1,1,2,3])
                if u>0:break
            starts.append(np.array([w[0],w[1],u,w[2],w[3],w[4],w[5]]))
        for x in starts:
            s=solve_ivp(f,(0,1e6),x,method='BDF',jac=J,rtol=1e-8,atol=1e-12); z=s.y[:,-1]
            assert abs(W@z-[T,U]).max()<1e-4
            k=(round(z[0],5),round(z[1],7),'vp %.3g'%red(J(0,z)).real.max()); ends[k[:2]]=(ends.get(k[:2],(0,))[0]+1,k[2])
        print(T,U,'eps',e,ends,flush=True)
