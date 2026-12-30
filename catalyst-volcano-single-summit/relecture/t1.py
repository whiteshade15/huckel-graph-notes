# Theoreme 1 : X_i par differences finies, formule de la courbure, "ssi" par optimisation convexe (cvxpy si present)
import numpy as np
from outils import *
rg=np.random.default_rng(11)
A=np.array
# (a,b,Sm)
M={'LH':(A([[1,0,0],[1,0,0],[0,1,1.]]),A([[0,1,0],[0,0,1],[2,0,0.]]),A([[1,1,1.]])),
 'CO+O2':(A([[1,0,0],[2,0,0],[0,1,1.]]),A([[0,1,0],[0,0,2],[2,0,0.]]),A([[1,1,1.]])),
 'LH+inhib A*+*<->I(s=2)':(A([[1,0,0,0],[1,0,0,0],[0,1,1,0],[1,1,0,0.]]),A([[0,1,0,0],[0,0,1,0],[2,0,0,0],[0,0,0,1.]]),A([[1,1,1,2.]])),
 'bidentee A->B+*':(A([[2,0,0],[0,1,0],[0,0,1.]]),A([[0,1,0],[1,0,1],[1,0,0.]]),A([[1,2,1.]])),
 'LH deux sortes de sites':(A([[1,0,0,0],[0,0,1,0],[0,1,0,1.]]),A([[0,1,0,0],[0,0,0,1],[1,0,1,0.]]),A([[1,1,0,0],[0,0,1,1.]]))}
import cvxpy as cp
def Vopt(a,b,sg,Sm,S,lf,lb):
    n=a.shape[1]; u=cp.Variable(n); rho=cp.Variable(); c=[]
    for i in range(len(sg)):
        if sg[i]>0: c.append(cp.log_sum_exp(cp.hstack([np.log(sg[i])+rho,lb[i]+b[i]@u]))<=lf[i]+a[i]@u)
        else: c.append(lb[i]+b[i]@u==lf[i]+a[i]@u)
    for q in range(len(S)):
        J=Sm[q]>0; c.append(cp.log_sum_exp(np.log(Sm[q][J])+u[np.where(J)[0]])<=np.log(S[q]))
    p=cp.Problem(cp.Maximize(rho),c); p.solve(solver=cp.CLARABEL); return p.value
for nom,(a,b,Sm) in M.items():
    sg=sigma(a,b); m=len(sg); n=a.shape[1]; e1=e2=0; ok=bad=0; nneg=0; gapneg=9; gappos=0; XSmin=9
    for t in range(200):
        th=rg.dirichlet(np.ones(n)*.5)+1e-4; be=np.exp(rg.normal(-.5,2,m)); lf,lb=etat(a,b,sg,th,be); S=Sm@th; u=np.log(th)
        X,XS,cd=controle(a,b,sg,Sm,th,be)
        if cd>1e5 or max(abs(X).max(),abs(XS).max())>30: continue
        h=1e-5; fd=[]
        for i in range(m):
            v=[newton(a,b,sg,Sm,S,lf+s*h*np.eye(m)[i],lb+s*h*np.eye(m)[i],u,0.)[1] for s in(1,-1)]; fd.append((v[0]-v[1])/2/h)
        fs=[]
        for q in range(len(S)):
            v=[newton(a,b,sg,Sm,S*np.exp(s*h*np.eye(len(S))[q]),lf,lb,u,0.)[1] for s in(1,-1)]; fs.append((v[0]-v[1])/2/h)
        e1=max(e1,abs(np.array(fd)-X).max()/(1+abs(X).max()),abs(np.array(fs)-XS).max()/(1+abs(XS).max()))
        # courbure
        q=rg.normal(0,1,m); qb=rg.normal(0,1,m); h=1e-3; P=[newton(a,b,sg,Sm,S,lf+x*q,lb+x*qb,u,0.) for x in(-h,h)]
        d2=(P[0][1]+P[1][1])/h/h; du=(P[1][0]-P[0][0])/2/h
        dbe=np.array([ (np.exp(lb+h*qb+b@P[1][0]-P[1][1])-np.exp(lb-h*qb+b@P[0][0]-P[0][1]))/2/h ])[0]/np.where(sg>0,sg,1)
        form=-(X*np.where(sg>0,dbe**2/be/(1+be),0)).sum()-sum(XS[k]/S[k]*(Sm[k]*th*du**2).sum() for k in range(len(S)))
        e2=max(e2,abs(d2-form)/(1+abs(form)+abs(du).max()**3))
        neg=min(X.min(),XS.min()); XSmin=min(XSmin,XS.min())
        if t<60:
            g=Vopt(a,b,sg,Sm,S,lf,lb)
            if neg<-1e-3: nneg+=1; gapneg=min(gapneg,g)
            elif neg>=-1e-9: ok+=1; gappos=max(gappos,abs(g))
    print(f"{nom:26s} sigma={sg} | err X (DF) {e1:.1e} | err courbure {e2:.1e} | X>=0: {ok} cas, |ln V/r|max {gappos:.1e} | X<0: {nneg} cas, ln V/r min {gapneg:.1e} | X_S min {XSmin:.2f}")
