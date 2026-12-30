# identite X_S = S * sum_i P_i X_i / sum_j s_j^2 th_j (P_i = a_i.s), s_j quelconques, mecanismes au hasard
import numpy as np, itertools
from outils import *
rg=np.random.default_rng(1); e=0; nb=0; nneg=0
while nb<3000:
    n=int(rg.integers(2,5)); s=rg.integers(1,4,n); comp=[c for c in itertools.product(range(4),repeat=n) if 0<np.dot(c,s)<=4]; a=[];b=[]
    for i in range(n):
        c=comp[rg.integers(len(comp))]; w=[d for d in comp if np.dot(d,s)==np.dot(c,s) and d!=c]
        if not w: break
        a.append(c); b.append(w[rg.integers(len(w))])
    if len(a)<n: continue
    a=np.array(a,float); b=np.array(b,float); sg=sigma(a,b)
    if sg is None: continue
    th=rg.dirichlet(np.ones(n))+1e-3; be=np.exp(rg.normal(0,1.5,n)); X,XS,c=controle(a,b,sg,s[None,:]*1.,th,be)
    if c>1e8: continue
    nb+=1; nneg+=XS[0]<0; f=(s@th)*((a@s)*X).sum()/(s*s*th).sum(); e=max(e,abs(f-XS[0])/(1+abs(X).max()))
print("mecanismes",nb,"| erreur relative max de l'identite",e,"| X_S<0 :",nneg)
