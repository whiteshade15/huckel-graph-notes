# (A) recherche de contre-exemple au theoreme 3 ; (B) test de la caracterisation "L>=0" par enumeration ; (C) plusieurs sortes de sites
import numpy as np, itertools, time
from outils import *
rg=np.random.default_rng(7)
def tir(a,b,sg,Sm,N,sc=6,irr=0):
    """min des X_i (sigma>0) sur N etats (theta,beta) tires au large, en lot"""
    m,n=a.shape; Q=len(Sm); c=sg>0
    th=np.exp(rg.uniform(-sc,0,(N,n))); be=np.exp(rg.uniform(-sc,sc*.7,(N,m)))
    if irr: be*= (rg.random((N,m))>irr)|~c
    F=np.where(c,sg*(1+be),be+1e-3); B=np.where(c,sg*be,be+1e-3)
    A=np.zeros((N,n+1,m+Q)); A[:,:n,:m]=np.swapaxes(a*F[:,:,None]-b*B[:,:,None],1,2); A[:,:n,m:]=-np.swapaxes(Sm*th[:,None,:],1,2); A[:,n,:m]=sg
    sca=abs(A[:,:n]).max(2,keepdims=True); A[:,:n]/=sca
    ok=abs(np.linalg.det(A))>1e-9; z=np.linalg.solve(A[ok],np.tile(np.r_[np.zeros(n),1][:,None],(ok.sum(),1,1)))[:,:,0]
    X=z[:,:m]*sg; return X[:,c].min(), z[:,m:].min(), ok.sum()
# ---- (A)
t0=time.time(); nb=0; mn=9; mnS=9; prod=0; self_=0; defo=0; courb=-9; uni=0; tests=0
while time.time()-t0<60:
    n=int(rg.integers(2,6)); s=rg.integers(1,4,n); m=rg.integers(1,4,n); a=np.diag(m).astype(float); b=np.zeros((n,n))
    for i in range(n):
        rem=s[i]*m[i]
        while rem>0:
            J=[j for j in range(n) if s[j]<=rem]
            if not J: break
            j=rg.choice(J); b[i,j]+=1; rem-=s[j]
        if rem: b[i]=-1
    if (b<0).any() or (a==b).all(1).any(): continue
    sg=sigma(a,b)
    if sg is None or sg.min()<=0: continue
    # inhibiteurs, y compris formes a partir de plusieurs especes (extension)
    ni=int(rg.integers(0,3)); A=np.pad(a,((0,ni),(0,ni))); Bm=np.pad(b,((0,ni),(0,ni))); ss=list(s)
    for k in range(ni):
        c=np.zeros(n+ni); c[rg.integers(n)]+=rg.integers(1,3)
        if rg.random()<.5: c[rg.integers(n+k)]+=1
        A[n+k]=c; Bm[n+k,n+k]=1; ss.append(c[:len(ss)]@np.array(ss))
    sG=np.r_[sg,np.zeros(ni)]; Sm=np.array([ss],float)
    x,xs,_=tir(A,Bm,sG,Sm,300,irr=.2); nb+=1; mn=min(mn,x); mnS=min(mnS,xs)
    prod+=((b>0).sum(1)>1).any(); self_+=((a>0)&(b>0)).any()
    # une droite : concavite et unicite par departs multiples
    N=n+ni; th=rg.dirichlet(np.ones(N)*.5)+1e-3; be=np.exp(rg.normal(-1,2,N)); lf,lb=etat(A,Bm,sG,th,be); S=Sm@th; u=np.log(th); rho=0.
    q=rg.normal(0,1,N); qb=rg.normal(0,1,N); f=[]
    try:
        for y in np.arange(0,2.01,.1):
            if (sG*(lf-lb+y*(q-qb))).sum()<=.05: break
            u,rho,g=newton(A,Bm,sG,Sm,S,lf+y*q,lb+y*qb,u,rho)
            if g>1e-9: break
            f.append(rho)
        if len(f)>3: tests+=1; courb=max(courb,np.diff(f,2).max())
        for _ in range(5):
            v,rh,g=newton(A,Bm,sG,Sm,S,lf,lb,np.log(rg.dirichlet(np.ones(N)*.3)+1e-5),rg.normal(0,4),it=200)
            if g<1e-10: uni+=1; assert abs(rh)<1e-6,('second etat',rh,A,Bm)
    except np.linalg.LinAlgError: defo+=1
print(f"(A) classe du th. 3 : {nb} mecanismes ({prod} a produits de plusieurs sortes, {self_} ou une etape consomme et produit la meme espece), 300 etats chacun, etapes irreversibles comprises\n    min X_i = {mn:.2e}, min X_S/S = {mnS:.2e} ; {tests} droites, d2 max = {courb:.2e} ; {uni} departs aleatoires convergent tous vers le meme etat")
# ---- (B)
def critere(a,b,sg):
    C=sg>0; E=~C; n=a.shape[1]
    if E.any():
        U,s,V=np.linalg.svd((a-b)[E]); P=V[(s>1e-9).sum():].T
    else: P=np.eye(n)
    M=a[C]@P
    if M.shape[0]!=M.shape[1] or abs(np.linalg.det(M))<1e-9: return False
    L=P@np.linalg.inv(M); return L.min()>-1e-9
t0=time.time(); tab={}; ex=[]; seen=set(); 
while time.time()-t0<75:
    n=int(rg.integers(2,5)); s=np.r_[1,rg.integers(1,3,n-1)]; 
    comp=[c for c in itertools.product(range(4),repeat=n) if 0<np.dot(c,s)<=3]; byw={}
    for c in comp: byw.setdefault(int(np.dot(c,s)),[]).append(c)
    a=np.zeros((n,n)); b=a.copy()
    for i in range(n):
        w=byw[int(rg.integers(1,4))]; 
        if len(w)<2: continue
        i1,i2=rg.choice(len(w),2,replace=False); a[i]=w[i1]; b[i]=w[i2]
    if (a.sum(1)==0).any(): continue
    key=(tuple(s),tuple(sorted(map(tuple,np.c_[a,b]))))
    if key in seen: continue
    seen.add(key); sg=sigma(a,b)
    if sg is None or (a-b)[:, :].any(0).sum()<n: continue
    cr=critere(a,b,sg); x,_,k=tir(a,b,sg,np.array([s],float),1500,sc=9); num=x>-1e-7
    kk=(cr,num,'avec etape sigma=0' if (sg==0).any() else 'sans'); tab[kk]=tab.get(kk,0)+1
    if cr!=num: ex.append((a,b,s,sg,x))
print("(B) (critere L>=0, aucun X<0 observe, type) :",tab,"| desaccords :",len(ex))
for e in ex[:3]: print(e)
