import numpy as np, sympy as sp, mpmath as mp, sys, time
from scipy.integrate import solve_ivp
from fractions import Fraction as Fr
mp.mp.dps=60
def net(m,k):
    M=m+k; sp_=['A','B']+['Y%d'%j for j in range(1,m+1)]+['C%d'%j for j in range(1,M+1)]
    ix={s:i for i,s in enumerate(sp_)}; n=len(sp_)
    def c(*l):
        v=[0]*n
        for s in l: v[ix[s]]+=1
        return tuple(v)
    irr=[(c('B'),c('A')),(c('A','B'),c('B','B'))]; rev=[]
    for j in range(2,m+1): rev.append((c('Y1','Y%d'%(j-1)),c('Y%d'%j)))
    for j in range(1,M+1): rev.append((c('B' if j==1 else 'C%d'%(j-1),'Y1'),c('C%d'%j)))
    R=[(a,b,1,0) for a,b in irr]+[(b,a,0,1) for a,b in irr]
    for a,b in rev: R+=[(a,b,1,0),(b,a,1,0)]
    return sp_,irr,rev,R
def rank(v): return sp.Matrix(v).rank()
def struct(m,k):
    s,irr,rev,R=net(m,k); cx=sorted(set(x for r in irr+rev for x in r))
    par={x:x for x in cx}
    def f(x):
        while par[x]!=x:x=par[x]
        return x
    for a,b in irr+rev: par[f(a)]=f(b)
    L=len(set(map(f,cx))); vec=[[q-p for p,q in zip(a,b)] for a,b in irr+rev]; r=rank(vec)
    eA=[1]+[0]*(len(s)-1); nontriv=rank(vec+[eA])>r
    # forte connexite: composantes par atteignabilite
    adj={x:set() for x in cx}
    for a,b in irr: adj[a].add(b)
    for a,b in rev: adj[a].add(b);adj[b].add(a)
    def reach(x):
        S={x};st=[x]
        while st:
            for z in adj[st.pop()]:
                if z not in S:S.add(z);st.append(z)
        return S
    nt=lambda x:any(x not in reach(z) for z in reach(x))
    return dict(n=len(s),N=len(cx),L=L,rank=r,defi=len(cx)-L-r,maxmol=max(map(sum,cx)),nontriv=nontriv,nonterm=(nt(irr[0][0]),nt(irr[1][0])))
def rhs_factory(m,k,eps):
    s,irr,rev,R=net(m,k); E=np.array([r[0] for r in R]); D=np.array([np.subtract(r[1],r[0]) for r in R]); K=np.array([r[2]+eps*r[3] for r in R],float)
    def f(t,x): return D.T@(K*np.prod(np.power(np.maximum(x,0),E),axis=1))
    def J(t,x):
        x=np.maximum(x,1e-300); mon=K*np.prod(np.power(x,E),axis=1); return D.T@((mon[:,None]*E)/x[None,:])
    return s,f,J
def ss(m,k,eps,lam,T=None,U=None):
    M=m+k; T=mp.mpf(lam) if T is None else mp.mpf(T); U=(M+1)*mp.mpf(lam) if U is None else mp.mpf(U); eps=mp.mpf(eps)
    def bof(y):
        S=sum(y**j for j in range(M+1)); 
        # S b(eps+b)+b(1+eps b)=T(eps+b)
        A=S+eps; B=S*eps+1-T; C=-T*eps
        d=mp.sqrt(B*B-4*A*C); return (-B+d)/(2*A) if B<0 else -2*C/(B+d)
    def G(y):
        b=bof(y); return sum(j*y**j for j in range(1,m+1))+b*sum(j*y**j for j in range(1,M+1))-U
    lo,hi=mp.mpf(0),U
    for _ in range(190):
        mid=(lo+hi)/2
        if G(mid)>0:hi=mid
        else:lo=mid
    y=(lo+hi)/2; b=bof(y); return b*(1+eps*b)/(eps+b),b,y
if __name__=='__main__':
    for m,k in [(1,1),(1,2),(2,1),(2,3),(3,2),(4,3),(5,1),(1,5)]: print(m,k,struct(m,k))
    for m,k in [(1,1),(1,2),(2,1),(3,2),(2,3)]:
        for d in ['0.1','0.7']:
            d=mp.mpf(d); out=[]
            for p in (4,8,14,20):
                eps=mp.mpf(10)**-p; K=mp.mpf(m)**(mp.mpf(m+k)/k)*(d/(1-d))**(mp.mpf(m)/k); Ls=K*eps**(-mp.mpf(m)/k)
                # premier passage: balayage puis bissection
                l0=mp.mpf(2); lam=l0; top=False; bad=None; mx=0
                while lam<100*Ls+100:
                    a=ss(m,k,eps,lam)[0]; mx=max(mx,a)
                    if a<1-d or a>1+d: bad=lam;break
                    l0=lam; lam*=mp.mpf('1.3')
                if bad:
                    lo,hi=l0,bad
                    for _ in range(40):
                        mid=(lo+hi)/2
                        if abs(ss(m,k,eps,mid)[0]-1)<=d: lo=mid
                        else: hi=mid
                    out.append((p,mp.nstr(lo/Ls,8) if bad>2 else 'lam1 non admissible'))
            print(m,k,mp.nstr(d,2),out,flush=True)
