#!/usr/bin/env python3
"""python3 e3_multi.py > e3.txt : theoreme 4 (2 sortes de sites), signe de lambda_q, theoreme 7, courbure du theoreme 3."""
import itertools, numpy as np, sympy as sp
rng=np.random.default_rng(3)
# 4 especes : 0,1 sur la sorte 1 ; 2,3 sur la sorte 2 ; s=1 ; donc 4-2+1 = 3 etapes ; ordre <=2 par sorte
C1=[(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]; C=[p+q for p in C1 for q in C1]
E=[(c,d) for c in C for d in C if c<d and sum(c[:2])==sum(d[:2]) and sum(c[2:])==sum(d[2:])]
T=[tuple(E[i] for i in rng.choice(len(E),3,replace=False)) for _ in range(40000)]
from math import gcd
nT4=0; mn=9; bad=0; lamneg=[]; ntot=0; disc=0
sT=np.array([[1,1,0,0],[0,0,1,1]],float)
def sol(a,b,sg,nb,L=2.5):
    th=np.exp(rng.normal(0,L,(nb,4))); be=np.exp(rng.normal(0,L,(nb,3))); F=sg*(1+be); B=sg*be
    J=F[:,:,None]*a-B[:,:,None]*b; G=np.zeros((nb,5,5)); G[:,:4,:3]=J.transpose(0,2,1)
    for q in (0,1): G[:,:4,3+q]=-sT[q]*th
    G[:,4,:3]=sg; G/=np.abs(G).max(2,keepdims=True); rh=np.zeros((nb,5,1)); rh[:,4]=1/sg.max()
    ok=np.linalg.cond(G)<1e10; x=np.linalg.solve(G[ok],rh[ok])[:,:,0]; return x[:,:3]*sg,x[:,3:],th[ok],be[ok]
vus=set()
for t in T:
    if frozenset(t) in vus: continue
    vus.add(frozenset(t))
    a=np.array([x[0] for x in t]); b=np.array([x[1] for x in t]); D=a-b
    if np.linalg.matrix_rank(D)!=2: continue
    k=np.cross(*np.linalg.svd(D.T)[2][:2]); k=k/np.abs(k).max()
    if np.abs(k).min()<1e-9: continue
    for i in range(3):
        if k[i]<0: a[i],b[i]=b[i].copy(),a[i].copy()
    sg=np.abs(k); ntot+=1
    cl=all((a[i,:2]>0).sum()<=1 and (a[i,2:]>0).sum()<=1 for i in range(3)) and all((a[:,j]>0).sum()==1 for j in range(4))
    X,l,th,be=sol(a,b,sg,300)
    if cl:
        X,l,th,be=sol(a,b,sg,5000,4.); nT4+=1; mn=min(mn,X.min(),l.min()); bad+=(X.min()<-1e-9)
    else:
        g=(X.min(1)>1e-3)&(l.min(1)<-1e-3)
        if g.any(): i=np.where(g)[0][0]; lamneg.append((a.tolist(),b.tolist(),sg.tolist(),th[i].round(4).tolist(),be[i].round(4).tolist(),X[i].round(3).tolist(),l[i].round(4).tolist()))
print("theoreme 4 :",ntot,"mecanismes a 3 etapes toutes actives, 2 sortes ; dans la classe :",nT4,"; plus petit X_i ou lambda_q : %.2e"%mn,"; violations",bad)
print("hors classe : mecanismes avec un etat ou tous les X_i>0 et un lambda_q<0 :",len(lamneg)); print("  exemple",min(lamneg,key=lambda z:(np.sum(z[0])+np.sum(z[1]))) if lamneg else None)
# theoreme 7 : 1 sorte, 3 especes, s=1, ordre<=3
C=[c for c in itertools.product(range(4),repeat=3) if 0<sum(c)<=3]; E=[(c,d) for c in C for d in C if c<d and sum(c)==sum(d)]
def lnr7(a,b,sg,K,k1,k1p,i):   # K : ln(k/k') des etapes equilibrees
    o=[j for j in range(3) if j!=i]; A=np.vstack([(a-b)[o],[1,1,1]]); u=np.linalg.solve(A.astype(float),np.r_[-K,0.]); u-=np.log(np.exp(u).sum())
    v=np.exp(k1+a[i]@u)-np.exp(k1p+b[i]@u); return np.log(v) if v>0 else np.nan
n7=0; mx=-9
while n7<4000:
    t=[E[i] for i in rng.choice(len(E),3,replace=False)]; a=np.array([x[0] for x in t]); b=np.array([x[1] for x in t]); D=a-b
    if np.linalg.matrix_rank(D)!=2: continue
    k=np.cross(*np.linalg.svd(D.T)[2][:2])
    for i in range(3):
        if k[i]<0: a[i],b[i]=b[i].copy(),a[i].copy()
    act=[i for i in range(3) if abs(k[i])>1e-9]; i=rng.choice(act); p=rng.normal(0,3,4); q=rng.normal(0,2,4)
    v=np.array([lnr7(a,b,k,p[:2]+q[:2]*x,p[2]+q[2]*x,p[3]+q[3]*x,i) for x in np.linspace(-3,3,121)])
    d=np.diff(v,2); d=d[np.isfinite(d)&(np.abs(v[1:-1])<200)] ; n7+=1
    if len(d): mx=max(mx,d.max())
print("theoreme 7 :",n7,"mecanismes, plus grande derivee seconde discrete : %.1e"%mx)
# theoreme 3, seconde consequence, sur l'exemple 5 en t=27/20
from mpmath import mp,mpf,log,exp
src=open('e2_ex5.py').read().split("def extr")[0]; exec(src)
k=[mpf(x) for x in K5(mpf(27)/20)]; r,w,a,b=etat(k); be=k[1]*a/r; XA=X(k)[0]; h=mpf(10)**-8
g=lambda x:log(etat([k[0]*exp(x/(1+be)),k[1]*exp(x/be)]+k[2:])[0])
print("theoreme 3 (descripteur construit, exemple 5) : pente %.1e, courbure %.8f, formule %.8f"%((g(h)-g(-h))/(2*h),(g(h)-2*g(0)+g(-h))/h**2,-XA/(be*(1+be))))
kk=lambda y:K5(exp(y/4)); y0=4*log(mpf(27)/20); G=lambda y:etat(kk(y)); h=mpf(10)**-8
s0,sp1,sm=G(y0),G(y0+h),G(y0-h); num=(log(sp1[0])-2*log(s0[0])+log(sm[0]))/h**2
def betas(y):
    r,w,a,b=G(y); q=[mpf(z) for z in kk(y)]; return [q[1]*a/r,q[3]*b/r,q[5]*w**2/r]
b0,bp,bm=betas(y0),betas(y0+h),betas(y0-h); x=X(kk(y0)); XS=2*x[2]+x[0]+x[1]; XS=XS/(sum(s0[1:]))
form=-sum(x[i]*((bp[i]-bm[i])/(2*h))**2/(b0[i]*(1+b0[i])) for i in range(3))-XS*sum(s0[j]*((log(sp1[j])-log(sm[j]))/(2*h))**2 for j in (1,2,3))
print("theoreme 3 (exemple 5, t=27/20) : courbure numerique %.8f, formule %.8f"%(num,form))
