# (C) plusieurs sortes de sites, une route : classe "au plus une espece consommee par sorte de site et par etape, chaque espece consommee par une etape"
# (D) comptage exact des etats pour un contre-exemple a "X_S>0 toujours"  (E) minimum local strict fabrique par inclinaison
import numpy as np, itertools, time, sympy as sp
from outils import *
from t2lib import tir
rg=np.random.default_rng(21)
t0=time.time(); nb=0; mn=9; ml=9; hors=0; neg=0
while time.time()-t0<30:
    Q=int(rg.integers(2,4)); nq=rg.integers(2,4,Q); n=nq.sum(); m=n-Q+1; typ=np.repeat(np.arange(Q),nq); s=rg.integers(1,3,n)
    a=np.zeros((m,n)); b=a.copy(); bad=False; classe=rg.random()<.6
    for q in range(Q):
        J=np.where(typ==q)[0]
        if len(J)>m: bad=True;break
        E=rg.choice(m,len(J),replace=False)
        if classe:
            for i,j in zip(E,J): a[i,j]=rg.integers(1,3)
        else:
            for i in E: a[i,rg.choice(J)]+=1; a[i,rg.choice(J)]+=rg.integers(0,2)
        for i in E:
            rem=a[i,J]@s[J]
            while rem>0:
                K=[j for j in J if s[j]<=rem]
                if not K: bad=True;break
                j=rg.choice(K); b[i,j]+=1; rem-=s[j]
    if bad or (a==b).all(1).any(): continue
    if np.linalg.matrix_rank(a-b)!=m-1: continue
    sg=sigma(a,b)
    if sg is None or (sg<=0).any(): continue
    Sm=np.array([(typ==q)*s for q in range(Q)],float); x,xl,k=tir(a,b,sg,Sm,400,irr=.2 if classe else 0)
    if classe: nb+=1; mn=min(mn,x); ml=min(ml,xl)
    else: hors+=1; neg+=x<-1e-7
print(f"(C) {nb} mecanismes a 2 ou 3 sortes de sites dans la classe : min X_i={mn:.2e}, min lambda_q={ml:.2e} ; hors construction : {hors}, dont {neg} avec un X_i<0 observe")
# (D) 3* <-> 2*+C ; *+A+C <-> 2*+C ; A+C <-> 2A   (s=1)
R=sp.Rational; a=np.array([[3,0,0],[1,1,1],[0,1,1]]); b=np.array([[2,0,1],[2,0,1],[0,2,0]]); th=[R(26,100),R(4,100),R(70,100)]; be=[R(1,2),R(1,80),R(1,100)]
f=lambda e,v: sp.prod([x**int(k) for x,k in zip(v,e)]); kf=[(1+be[i])/f(a[i],th) for i in range(3)]; kb=[be[i]/f(b[i],th) for i in range(3)]
w,A=sp.symbols('w A'); v=[w,A,1-w-A]; r=[kf[i]*f(a[i],v)-kb[i]*f(b[i],v) for i in range(3)]
G=sp.groebner([sp.numer(sp.together(r[0]-r[1])),sp.numer(sp.together(r[1]-r[2]))],w,A,order='lex'); p=sp.Poly(G.exprs[-1],A); sols=[]
for ex in sp.Poly(p,A).nroots(n=40,maxsteps=500):
    if abs(sp.im(ex))<1e-20 and 0<sp.re(ex)<1:
        A0=sp.re(ex); q1=sp.Poly(sp.numer(sp.together((r[0]-r[1]).subs(A,A0))),w)
        for x in q1.nroots(n=30,maxsteps=500):
            if abs(sp.im(x))<1e-15 and 0<sp.re(x)<1-A0:
                x=sp.re(x)
                if abs((r[1]-r[2]).subs({w:x,A:A0}))<1e-12: sols.append((sp.N(x,6),sp.N(A0,6),sp.N(r[0].subs({w:x,A:A0}),6)))
X,XS,_=controle(a*1.,b*1.,np.ones(3),np.ones((1,3)),np.array(th,float),np.array(be,float)); 
F=np.array([float(1+x) for x in be]);B=np.array([float(x) for x in be]); Jd=(b-a).T@((a*F[:,None]-b*B[:,None])/np.array(th,float)); 
print("(D) etats positifs (w,A,r) :",sols,"X =",X.round(3),"X_S =",XS.round(3),"valeurs propres",np.linalg.eigvals(Jd).round(3))
# (E) LH reversible : direction convexe puis inclinaison commune
a=np.array([[1,0,0],[1,0,0],[0,1,1.]]);b=np.array([[0,1,0],[0,0,1],[2,0,0.]]);sg=np.ones(3);Sm=np.ones((1,3)); th=np.array([.05,.9,.05]);be=np.array([1.,.5,.5]); X,XS,_=controle(a,b,sg,Sm,th,be); lf,lb=etat(a,b,sg,th,be); u=np.log(th)
db=np.array([1.,0,0]); q=db/(1+be); qb=db/be   # u fixe, rho fixe, beta_1 varie
F=1+be;B=be; pente=(X*(1+be)*q-X*be*qb).sum(); q=q-pente; qb=qb-pente
print("(E) X =",X.round(3),"; ln r le long de la droite inclinee :",[(round(x,2),round(newton(a,b,sg,Sm,np.array([1.]),lf+x*q,lb+x*qb,u,0.)[1],5)) for x in(-.4,-.2,-.1,0,.1,.2,.4)],"; courbure predite",(-X*db**2/be/(1+be)).sum().round(4))
