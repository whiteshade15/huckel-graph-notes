#!/usr/bin/env python3
"""python3 e1_critere.py > e1.txt : petits mecanismes a 3 especes, enumeration complete (sauf s=(1,1,1), taille <= 3 : 6000 triplets tires au hasard) ; critere (ii) exact (fractions) contre recherche de X_i<0."""
import itertools, numpy as np, sympy as sp
rng=np.random.default_rng(1)
def crit(a,b,act,eq,n):
    N=sp.Matrix((a-b)[eq]).nullspace() if eq else [sp.eye(n)[:,j] for j in range(n)]
    P=sp.Matrix.hstack(*N); assert P.shape[1]==len(act)
    A=sp.Matrix(a[act])*P
    if A.det()==0: return False
    L=P*A.inv(); return all(x>=0 for x in L)
def signes(a,b,sg,s,act,nb=400,larg=4.):
    """resout (1) directement en nb etats au hasard ; renvoie min X_i, min X_S, nombre d'etats singuliers"""
    n=a.shape[1]; m=len(a)
    th=np.exp(rng.normal(0,larg,(nb,n))); be=np.exp(rng.normal(0,larg,(nb,m)))
    F=np.where(sg>0,sg*(1+be),be); B=np.where(sg>0,sg*be,be)   # r=1
    J=F[:,:,None]*a-B[:,:,None]*b
    G=np.zeros((nb,n+1,m+1)); G[:,:n,:m]=J.transpose(0,2,1); G[:,:n,m]=-s*th; G[:,n,:m]=sg
    G=G/np.abs(G).max(2,keepdims=True); rhs=np.zeros((nb,n+1,1)); 
    # derniere ligne : somme mu_i sigma_i=1 (normalisee par max sigma)
    rhs[:,n]=1/sg.max()
    ok=np.linalg.cond(G)<1e11
    x=np.linalg.solve(G[ok],rhs[ok])[:,:,0]
    X=x[:,:m]*sg
    return X[:,act].min() if len(X) else np.nan,(x[:,m]).min() if len(x) else np.nan,X
tot=dict(); 
for s,maxs in (((1,1,1),2),((1,1,1),3),((1,1,2),2),((1,1,2),3),((1,2,2),2),((1,2,3),3)):
    s=np.array(s); C=[c for c in itertools.product(range(maxs+1),repeat=3) if 0<np.dot(c,s)<=maxs]
    E=[(c,d) for c in C for d in C if c!=d and np.dot(c,s)==np.dot(d,s)]
    # orientation libre : on prend les paires non ordonnees et on oriente par le signe de sigma
    U=[(c,d) for c,d in E if c<d]; res={'ii':0,'non':0}; bad=[]; mn=9; eqn=0; T=list(itertools.combinations(U,3))
    if len(T)>6000: T=[T[i] for i in rng.choice(len(T),6000,replace=False)]
    for t in T:
        a=np.array([x[0] for x in t]); b=np.array([x[1] for x in t]); D=a-b
        if np.linalg.matrix_rank(D)!=2: continue
        k=sp.Matrix(D).T.nullspace()[0]; k=k*sp.ilcm(*[sp.fraction(x)[1] for x in k]); k=np.array([int(x) for x in k])
        for i in range(3):
            if k[i]<0: a[i],b[i]=b[i].copy(),a[i].copy()
        sg=np.abs(k); act=[i for i in range(3) if sg[i]>0]; eq=[i for i in range(3) if sg[i]==0]
        eqn+=bool(eq)
        c=crit(a,b,act,eq,3); m,ms,_=signes(a,b,sg.astype(float),s,act)
        res['ii' if c else 'non']+=1
        if c: 
            mn=min(mn,m,ms)
            if m<-1e-9 or ms<-1e-9: bad.append(('ii mais X<0',a.tolist(),b.tolist(),m,ms))
        elif m>-1e-7:
            m=min(signes(a,b,sg.astype(float),s,act,20000,6.)[0],signes(a,b,sg.astype(float),s,act,20000,2.)[0])
            if m>-1e-9: bad.append(('non (ii) mais X>=0',a.tolist(),b.tolist(),m))
        # sans equilibre : forme en clair
        if not eq:
            clair=all((a[i]>0).sum()==1 for i in range(3)) and all((a[:,j]>0).sum()==1 for j in range(3))
            if clair!=c: bad.append(('en clair',a.tolist()))
    print("s =",tuple(map(int,s)),"taille <=",maxs,":",len(T),"triplets ;",res,"dont avec etape equilibree",eqn,"; plus petit X (classe) %.2e"%mn,"; desaccords",len(bad)); 
    for z in bad[:4]: print("   ",z)
