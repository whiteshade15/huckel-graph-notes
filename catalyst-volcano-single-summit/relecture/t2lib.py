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
