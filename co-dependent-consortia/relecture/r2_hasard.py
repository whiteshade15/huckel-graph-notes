"""Recherche de contre-exemples aux theoremes 2 et 3 : reseaux aleatoires, m=1 (n=2) et m=2 (n=3), 1 ou 2 phenotypes par souche.
A z fixe, tout est lineaire en y : Y_s(z) est un cone engendre par <=2 rayons, et une configuration mixte existe en z
ssi Delta(z-z0) est dans le cone des echanges de n-1 souches. Grille polaire fine autour de z0 + loin. Flottant : cherche, ne prouve pas.
usage : r2_hasard.py m graine secondes"""
import numpy as np, sys, time
from collections import Counter
m,seed,T=int(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3]); n=m+1; g=np.random.default_rng(seed)
def grille(z0,fin=1):
    na=2 if m==1 else 72*fin; th=np.arange(na)*2*np.pi/na+(.013 if m==2 else 0); r=np.concatenate([np.geomspace(3e-3,40,28*fin)])
    d=np.array([[1.],[-1.]]) if m==1 else np.stack([np.cos(th),np.sin(th)],1)
    P=(z0+(r[:,None,None]*d[None]*np.maximum(z0,.3))).reshape(-1,m)
    Q=np.maximum(P,0); return Q[np.abs(Q-z0).max(1)>1e-6]
def souche(cl):
    h=int(g.integers(1,3)); s=dict(h=h,k=g.exponential(2,h)+.1,d=g.exponential(1,h)+.05)
    s['A']=np.zeros((h,m)); s['x']=np.zeros((h,m)); s['q']=np.zeros((h,h,m)); s['prod']=[]
    food,poi,sig=cl['food'],cl['poi'],cl['sig']
    for i in range(h):
        for p in range(m):
            if food[p] and g.random()<.55: s['A'][i,p]=g.choice(cl['exps'])
            if poi[p] and g.random()<.5: s['x'][i,p]=g.exponential(1.5)
            for j in range(h):
                if j!=i and sig[p] and g.random()<.6: s['q'][i,j,p]=g.exponential(1.5)
            for _ in range(1):
                if g.random()<.6:
                    A=np.zeros(m)
                    if g.random()<.4: A[g.integers(m)]=g.choice([.5,1,2])
                    s['prod'].append((i,p,A,g.exponential(3)))
        if cl['mange'] and s['A'][i].sum()<1: s['A'][i,g.integers(m)]=g.choice([1,2])
    return s
def mats(s,Z):
    h=s['h']; N=len(Z); M=np.zeros((N,h,h)); E=np.zeros((N,m,h))
    for i in range(h):
        f=s['k'][i]*np.prod(Z**s['A'][i],1); M[:,i,i]+=f-s['d'][i]-Z@s['x'][i]; E[:,:,i]-=f[:,None]*s['A'][i]+Z*s['x'][i]
        for j in range(h):
            if j!=i: w=Z@s['q'][i,j]; M[:,i,i]-=w; M[:,j,i]+=w; E[:,:,i]-=Z*s['q'][i,j]
    for i,p,A,c in s['prod']:
        f=c*np.prod(Z**A,1); E[:,p,i]+=f; E[:,:,i]-=f[:,None]*A
    return M,E
def rayons(M,tol=1e-9):
    h=M.shape[1]; N=len(M)
    if h==1: return np.ones((N,1,1)),M[:,0,:]>=-tol
    c=[np.tile([1.,0.],(N,1)),np.tile([0.,1.],(N,1))]
    for r in (0,1):
        v=np.stack([-M[:,r,1],M[:,r,0]],1); sg=np.where(v.sum(1)<0,-1,1)[:,None]; v=v*sg; v=v/np.maximum(np.abs(v).sum(1),1e-30)[:,None]; c.append(v)
    R=np.stack(c,1); ok=(R>=-1e-12).all(2)&(np.abs(R).sum(2)>.5)&(np.einsum('nij,nkj->nki',M,R)>=-tol).all(2)
    return R,ok
def lam(M): return np.linalg.eigvals(M).real.max()
def dans_cone(V,ok,U):   # U (N,m) dans le cone des V (N,k,m) admissibles ?
    k=V.shape[1]
    if m==1: return (ok&(V[:,:,0]*U[:,:1]>0)).any(1)
    r=np.zeros(len(U),bool)
    for a in range(k):
        for b in range(a+1,k):
            D=V[:,a,0]*V[:,b,1]-V[:,a,1]*V[:,b,0]; bad=np.abs(D)<1e-14; D=np.where(bad,1,D)
            s=(U[:,0]*V[:,b,1]-U[:,1]*V[:,b,0])/D; t=(V[:,a,0]*U[:,1]-V[:,a,1]*U[:,0])/D
            r|=ok[:,a]&ok[:,b]&~bad&(s>=0)&(t>=0)
    return r
def mixte(S,z0,D,Z):
    W=[]
    for s in S:
        M,E=mats(s,Z); R,ok=rayons(M); W.append((np.einsum('npi,nki->nkp',E,R),ok))
    U=(Z-z0)*D; r=np.zeros(len(Z),bool)
    for o in range(n):
        I=[i for i in range(n) if i!=o]; r|=dans_cone(np.concatenate([W[i][0] for i in I],1),np.concatenate([W[i][1] for i in I],1),U)
    return r
def complet_z0(S,z0):    # combinaison strictement positive des echanges egale a 0, avec un rayon choisi par souche (regle : unique)
    V=[]
    for s in S:
        M,E=mats(s,z0[None]); R,ok=rayons(M,1e-7)
        if not ok.any(): return False
        v=(R[0][ok[0]].mean(0))@E[0].T; V.append(v)
    V=np.array(V)
    if m==1: return V[0,0]*V[1,0]<0
    w=np.array([V[1,0]*V[2,1]-V[1,1]*V[2,0],V[2,0]*V[0,1]-V[2,1]*V[0,0],V[0,0]*V[1,1]-V[0,1]*V[1,0]])
    return (w>1e-9).all() or (w<-1e-9).all()
def classe(nom):
    c=dict(food=[1]*m,poi=[1]*m,sig=[1]*m,exps=[.5,1,2],mange=False); p=int(g.integers(m))
    if nom=='ii': c['poi'][p]=c['sig'][p]=0
    if nom=='iii_pasnourr': c['sig'][p]=0; c['food'][p]=0
    if nom=='iv':
        for q in range(m):
            if g.random()<.5: c['food'][q]=0
            else: c['poi'][q]=c['sig'][q]=0
    if nom=='mange': c.update(mange=True,exps=[1,2])
    return c
if T==0: noms=[]
stat=Counter(); t0=time.time(); noms=['libre','ii','iii_pasnourr','iv','mange','non_regle']; sus=[]
while time.time()-t0<T:
    nom=noms[g.integers(len(noms))]; cl=classe(nom); S=[souche(cl) for _ in range(n)]; D=g.exponential(1,m)+.1; z0=g.exponential(1,m)+.1
    L=[lam(mats(s,z0[None])[0][0]) for s in S]
    if nom=='non_regle':
        if min(L)<0 or max(L)<.05: continue
    else:
        if any((s['d']+l<=0).any() for s,l in zip(S,L)): continue
        for s,l in zip(S,L): s['d']=s['d']+l
    if not complet_z0(S,z0): continue
    stat[nom,'complet']+=1
    if mixte(S,z0,D,grille(z0)).any(): continue
    if mixte(S,z0,D,grille(z0,8)).any(): stat[nom,'ratrape par grille fine']+=1; continue
    stat[nom,'CO-DEPENDANT']+=1
    if nom=='libre':
        F=[any(s['A'][:,p].any() for s in S) for p in range(m)]; P=[any(s['x'][:,p].any() for s in S) for p in range(m)]; Q=[any(s['q'][:,:,p].any() for s in S) for p in range(m)]
        amin=min(s['A'].sum(1).min() for s in S)
        viol=[] 
        if not all(a or b for a,b in zip(P,Q)): viol.append('ii')
        if any((not q) and not(f and p) for f,p,q in zip(F,P,Q)): viol.append('iii')
        if not any(f and(p or q) for f,p,q in zip(F,P,Q)): viol.append('iv')
        if amin>=1: viol.append('mange')
        for v in viol: stat['libre','VIOLE '+v]+=1
        if any(q and not f for f,q in zip(F,Q)): stat['libre','dont signal non nourriture']+=1
        if amin>0: stat['libre','dont tous mangent (A<1)']+=1
    else: sus.append((nom,S,D,z0))
print('m',m,'graine',seed); [print('  ',*k,v) for k,v in sorted(stat.items())]
import pickle; 
if sus: print('SUSPECTS',[s[0] for s in sus][:20]); pickle.dump(sus,open(f'sus{m}_{seed}.pkl','wb'))
