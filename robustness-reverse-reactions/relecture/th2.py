import mpmath as mp, numpy as np
from scipy.integrate import solve_ivp
mp.mp.dps=40
def X(x,e):
    a,b,c=x; r1=b**2*c-e*a*c**2; r2=a*b**2*c-e*b**4; r3=b-a**2
    return [r1-r2+2*r3,-2*r1+2*r2-r3,r1-r2]
def Jac(x,e):
    a,b,c=x
    d1=[-e*c**2,2*b*c,b**2-2*e*a*c]; d2=[b**2*c,2*a*b*c-4*e*b**3,a*b**2]; d3=[-2*a,1,0]
    return [[d1[i]-d2[i]+2*d3[i] for i in range(3)],[-2*d1[i]+2*d2[i]-d3[i] for i in range(3)],[d1[i]-d2[i] for i in range(3)]]
for T in ['3.1','4','10','60']:
    T=mp.mpf(T); A=(mp.sqrt(1+8*T)-1)/4
    for p in (3,5,8,12):
        e=mp.mpf(10)**-p; c=lambda a:(T-a-2*a*a)/3
        F=lambda a:a**3*c(a)*(1-a)+e*(a**7-c(a)**2)
        # polynome en a: racines
        a_=mp.mpf(1); 
        import sympy as sp
        s=sp.symbols('s'); cs=(sp.Rational(str(mp.nstr(T,5)))-s-2*s*s)/3; P=sp.Poly(sp.expand(s**3*cs*(1-s)+sp.Rational(1,10**p)*(s**7-cs**2)),s)
        rts=[r for r in P.nroots(n=35,maxsteps=500) if abs(sp.im(r))<1e-25 and 0<sp.re(r)<A]
        for r in rts:
            a=mp.mpf(str(sp.re(r))); ev=mp.eig(mp.matrix(Jac((a,a*a,c(a)),e)),left=False,right=False); ev=sorted(ev,key=lambda z:abs(z))
            print('T',mp.nstr(T,4),'eps 1e-%d'%p,'a',mp.nstr(a,10),'(eT/3)^1/3=',mp.nstr((e*T/3)**(mp.mpf(1)/3),6),'A_T',mp.nstr(A,6),'vp',[mp.nstr(z,6) for z in ev[1:]],'-eT^2=',mp.nstr(-e*T*T,4))
print('ODE')
rng=np.random.default_rng(1)
for T in (4.,10.):
  for e in (1e-3,1e-5):
    f=lambda t,x:X(x,e); J=lambda t,x:Jac(x,e); ends={}
    for tr in range(40):
        w=rng.dirichlet([.7]*3)*T; s=solve_ivp(f,(0,1e8),[w[0],w[1]/2,w[2]/3],method='BDF',jac=J,rtol=1e-8,atol=1e-13)
        k=round(float(s.y[0,-1]),6); ends[k]=ends.get(k,0)+1
    print(T,e,ends,flush=True)
