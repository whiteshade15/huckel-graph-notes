import sympy as sp, numpy as np, random
from mpmath import mp,mpf,quad,inf,exp,pi,sin
t,s=sp.symbols('t s');a=sp.symbols('a0:4',positive=True);l=sp.symbols('l0:4')
P=sum(x*sp.exp(y*t+y**2*s) for x,y in zip(a,l));u=sp.log(P)
m=u.diff(t);b=m.diff(t);w=b.diff(t)
e=w.diff(s)-w.diff(t,2)-2*m*w.diff(t)-6*b*w
mp.dps=40
sub=dict(zip(a+l,[sp.Rational(3,7),2,sp.Rational(1,5),4,-1,sp.Rational(1,3),2,sp.Rational(7,2)]));sub.update({t:sp.Rational(1,3),s:sp.Rational(-1,5)})
print("eq(1) residu",sp.N(e.subs(sub),30))
for z in (0.3,-.7,.9): print("transf",z,quad(lambda x:exp(-z*x)*exp(x)/(1+exp(x))**2,[-inf,0,inf])-pi*z/sin(pi*z))
# lemme 0 a q=q0 exactement et q plus petits, poids adverses
rng=np.random.default_rng(1);bad=0;mn=9
for k in range(40000):
    n=int(rng.integers(1,8));g=np.exp(-rng.uniform(0,4)*rng.random(n));L=np.concatenate([[0],np.cumsum(g)]);D=L[-1];gm=g.min();q0=gm**4/(50*D**4)
    i=int(rng.integers(0,n+1)) if k%2 else (0 if k%4==0 else n)
    q=q0*rng.choice([1,.5,1e-3]);p=rng.dirichlet(np.full(n+1,.2))+1e-300;p[i]=0;p=p/p.sum()*q
    d=L-L[i];M=[(p*d**j).sum() for j in range(5)]
    k3=M[3]-3*M[1]*M[2]+2*M[1]**3;k4=M[4]-4*M[1]*M[3]-3*M[2]**2+12*M[1]**2*M[2]-6*M[1]**4
    c=k4>0 and (i!=n or k3<0) and (i!=0 or k3>0);bad+=not c
print("lemme 0 : echecs",bad,"/40000")
# valeurs atteintes : exposants {0..k-1,n}, etat initial, puis ajout avec poids eps (mpmath)
from hp import grid,ch,cum
mp.dps=80
for n in range(1,7):
    for k in range(1,n+1):
        E=list(range(k))+[n];sg=mpf(30)
        la={e:-sg*e*e for e in E}
        l=list(range(n+1));A=[la.get(e,mpf(-10)**1*sg*n*n*3) for e in l]
        z=ch(lambda x:cum([mpf(x) for x in l],A,x)[1],grid([mpf(x) for x in l],A,20))
        assert sum(1 for _,s in z if s<0)==k,(n,k,z)
print("valeurs atteintes OK n<=6")
