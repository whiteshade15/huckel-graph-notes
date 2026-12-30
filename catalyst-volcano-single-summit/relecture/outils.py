# Outils independants. Parametrage exact : theta>0, beta_i=B_i/(sigma_i r)>=0 et r sont LIBRES ; ils fixent k,k'. Tout etat stationnaire s'obtient ainsi.
import numpy as np
from itertools import product
def etat(a,b,sg,th,be,r=1.0,Ke=None):
    """rend kf,kb pour que (th,r) soit stationnaire ; etapes sigma=0 : F=B=be"""
    th=np.asarray(th,float); u=np.log(th); c=sg>0
    F=np.where(c,sg*r*(1+be),be); B=np.where(c,sg*r*be,be)
    with np.errstate(divide='ignore'): return np.log(F)-a@u, np.log(B)-b@u
def controle(a,b,sg,Sm,th,be,r=1.0):
    """X_i, X_Sq en resolvant (1) ; Sm : lignes = lois de conservation des sites"""
    c=sg>0; F=np.where(c,sg*r*(1+be),be); B=np.where(c,sg*r*be,be); n=len(th); m=len(sg); Q=len(Sm)
    A=np.block([[(a*F[:,None]-b*B[:,None]).T,-(Sm*th).T],[(sg*r)[None,:],np.zeros((1,Q))]])
    z=np.linalg.solve(A,np.r_[np.zeros(n),1]); return z[:m]*sg*r, z[m:]*(Sm@th), np.linalg.cond(A)
def newton(a,b,sg,Sm,S,lf,lb,u,rho,it=60):
    """resout l'etat stationnaire (mise a l'echelle par F) ; variables u=ln th, rho=ln r"""
    n=len(u)
    for _ in range(it):
        F=np.exp(lf+a@u); B=np.exp(lb+b@u); r=np.exp(rho); th=np.exp(u)
        g=np.r_[(F-B-sg*r)/F,(Sm@th-S)/S]
        J=np.block([[a-(B/F)[:,None]*b,-(sg*r/F)[:,None]],[Sm*th/S[:,None],np.zeros((len(S),1))]])
        d=np.linalg.solve(J,-g); t=min(1,2/max(1e-300,abs(d).max())); u=u+t*d[:n]; rho=rho+t*d[n]
        if abs(d).max()<1e-13: break
    return u,rho,abs(g).max()
def sigma(a,b):
    U,s,V=np.linalg.svd((a-b).T); rg=(s>1e-9).sum()
    if rg!=len(a)-1: return None
    x=V[-1]; x=x/x[np.argmax(abs(x))]; x[abs(x)<1e-9]=0
    if x.min()<0: return None
    return x/x[x>0].min()
