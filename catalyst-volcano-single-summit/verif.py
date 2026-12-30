#!/usr/bin/env python3
"""python3 verif.py > verif.txt   (sympy, numpy, scipy ; ~1 min)"""
import sympy as sp, numpy as np
from sympy import Rational as Q
r,w=sp.symbols('r w')
def etats_exact(k):
    """LH reversible : ka w-kma a=r, kb w-kmb b=r, k3 a b-km3 w^2=r, w+a+b=1. a,b lineaires en (w,r) ; w lineaire en r par le bilan ; reste un polynome en r."""
    ka,kma,kb,kmb,k3,km3=k
    W=(1+r/kma+r/kmb)/(1+ka/kma+kb/kmb); a=(ka*W-r)/kma; b=(kb*W-r)/kmb
    p=sp.Poly(sp.together(k3*a*b-km3*W**2-r).as_numer_denom()[0],r); out=[]
    for I,m in p.intervals(eps=Q(1,10**14)):
        lo,hi=I
        if lo<=0: continue
        sg=[(f.subs(r,lo)>0,f.subs(r,hi)>0) for f in (a,b,W)]
        assert all(x==y for x,y in sg)
        if all(x for x,_ in sg): out.append((lo,hi,sp.N(W.subs(r,lo),4),sp.N(a.subs(r,lo),4),sp.N(b.subs(r,lo),4)))
    return out
def drc(k,th,rr):
    a=np.array([[1,0,0],[1,0,0],[0,1,1]],float); b=np.array([[0,1,0],[0,0,1],[2,0,0]],float)
    kf=np.array([k[0],k[2],k[4]],float); kb=np.array([k[1],k[3],k[5]],float); th=np.array(th,float)
    F=kf*np.exp(a@np.log(th)); B=kb*np.exp(b@np.log(th)); J=a*F[:,None]-b*B[:,None]
    m=np.linalg.solve(np.block([[J.T,-th[:,None]],[np.ones((1,3)),np.zeros((1,1))]]),np.r_[0,0,0,1/rr]); return m[:3]*rr,m[3]
print("1. Volcan a deux sommets, A+*<->A*, B+*<->B*, A*+B*<->AB+2*, descripteur t=e^{x/4}")
K=lambda t:(148*t,Q(1,20)*t**-3,148*t**2,7*t**-2,7*t**-2,Q(1,7)*t**6)
assert sp.simplify((K(sp.Symbol('t'))[0]*K(sp.Symbol('t'))[2]*K(sp.Symbol('t'))[4])/(K(sp.Symbol('t'))[1]*K(sp.Symbol('t'))[3]*K(sp.Symbol('t'))[5])).is_number
print("   constante d'equilibre globale independante de t : oui")
import sys
grille=[Q(j,20) for j in range(2,61)]; val=[]
for t in grille:
    E=etats_exact(K(t)); assert len(E)==1; val.append((t,)+E[0])
mx=[v for i,v in enumerate(val) if 0<i<len(val)-1 and v[1]>val[i-1][2] and v[1]>val[i+1][2]]
mn=[v for i,v in enumerate(val) if 0<i<len(val)-1 and v[2]<val[i-1][1] and v[2]<val[i+1][1]]
for n,l in (('sommet',mx),('creux',mn)):
    for v in l:
        X,lam=drc([float(z) for z in K(v[0])],v[3:],float(v[1])); print("  ",n,"t =",v[0],"r =",sp.N(v[1],8),"(w,a,b) =",v[3:],"X =",np.round(X,3),"somme",round(X.sum(),6),"X_S =",round(lam,3))
print("   etat stationnaire unique (racines isolees exactement) en chacun des",len(grille),"points")
print("2. Deux temperatures optimales, etape 3 irreversible, u=e^{-1/T} (energies d'activation 1,8,2,4,3)")
KT=lambda u:(Q(1,200)*u,Q(256,55)*u**8,Q(1,37)*u**2,Q(4,37)*u**4,8*u**3,Q(0))
def scan(Kf,G):
    v=[]
    for u in G:
        E=etats_exact(Kf(u)); assert len(E)==1,(u,E); v.append((u,)+E[0])
    return v
G=[Q(j,80) for j in range(4,80)]; v=scan(KT,G)
for i in range(1,len(v)-1):
    if v[i][1]>v[i-1][2] and v[i][1]>v[i+1][2]: print("   sommet u =",v[i][0],"r =",sp.N(v[i][1],6))
    if v[i][2]<v[i-1][1] and v[i][2]<v[i+1][1]: print("   creux  u =",v[i][0],"r =",sp.N(v[i][1],6))
print("3. Classe C : mecanismes tires au hasard, cycles m_i X_i <-> m_i X_{i+1} (cas simple ; tests larges : relecture/t2.py, t5.py), etat trouve par bissection ; X_i et concavite")
from scipy.optimize import brentq
rg=np.random.default_rng(5)
# cycle X_1 -> ... -> X_n avec m_i X_i <-> m_i X_{i+1} et sigma_i=M/m_i ; etat calcule par tir : r donne, theta calcules en remontant le bilan
def etat(m,sg,kf,kb):
    n=len(m)
    def theta(r):   # resout le cycle ferme par bissection sur theta_1 (tout croit avec theta_1)
        def tour(l1):
            x=np.zeros(n); x[0]=l1
            for i in range(n-1,0,-1):   # theta_i a partir de theta_{i+1}
                nxt=x[(i+1)%n]; x[i]=np.log((sg[i]*r+kb[i]*np.exp(m[i]*nxt))/kf[i])/m[i]
            return x,np.log((sg[0]*r+kb[0]*np.exp(m[0]*x[1%n]))/kf[0])/m[0]-l1
        l=brentq(lambda z:tour(z)[1],-200,200,xtol=1e-13); return tour(l)[0]
    f=lambda lr:np.log(np.exp(theta(np.exp(lr))).sum()); lr=brentq(f,-90,90,xtol=1e-13); return np.exp(lr),theta(np.exp(lr))
minX=9;pire=-9;nt=0
for _ in range(400):
    n=int(rg.integers(2,5)); m=rg.integers(1,4,n); M=np.lcm.reduce(m); sg=M//m
    p=rg.normal(0,2.5,n); q=rg.normal(0,1,n); pb=p+rg.normal(-1.5,1,n); qb=rg.normal(0,1,n); f=[]
    for x in np.linspace(-1.5,1.5,7):
        kf=np.exp(p+q*x);kb=np.exp(pb+qb*x)
        if (sg*np.log(kf/kb)).sum()<=.3: f=[];break
        try: rr,th=etat(m,sg,kf,kb)
        except Exception: f=[];break
        a=np.diag(m).astype(float); b=np.roll(np.diag(m),1,axis=1).astype(float); F=kf*np.exp(a@th);B=kb*np.exp(b@th)
        if np.abs((F-B)/(sg*rr)-1).max()>1e-5: f=[];break
        J=a*F[:,None]-b*B[:,None]; mu=np.linalg.solve(np.block([[J.T,-np.exp(th)[:,None]],[sg[None,:]*1.,np.zeros((1,1))]]),np.r_[np.zeros(n),1/rr])
        minX=min(minX,(mu[:n]*sg*rr).min(),mu[n]); f.append(np.log(rr))
    if f: nt+=1; pire=max(pire,np.diff(f,2).max())
print("   droites suivies :",nt,"; plus petit X :",f"{minX:.2e}","; plus grande derivee seconde discrete de ln r :",f"{pire:.2e}","(attendu <= 0)")
