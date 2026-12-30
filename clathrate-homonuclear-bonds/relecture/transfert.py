"""Matrice de transfert (min,+) exacte. Colorages invariants par un reseau plan P=<p1,p2> ; la 3e direction est libre.
Donne la moyenne minimale de liaisons homo par maille sur TOUTES les periodes (et arrangements non periodiques) invariants par P.
Certificat entier : potentiel phi avec T(phi) >= phi + lambda*m partout (m mailles par couche)."""
import sys,time,itertools
import numpy as np
from fractions import Fraction
from reseau_voronoi import *
def base(p1,p2):
    n=np.cross(p1,p2); g=np.gcd.reduce(n); return (n//g).astype(int),int(g)
def prepare(p1,p2):
    nrm,m=base(p1,p2)   # m = nb de mailles par couche (indice dans le plan)
    # vecteur t tel que nrm.t=1
    t=next(np.array(v) for v in itertools.product(range(-3,4),repeat=3) if np.dot(v,nrm)==1)
    # forme reduite d'une translation : couche = nrm.v ; reste dans plan mod P
    A=np.array([p1,p2]).T
    cl=[]
    def cls(v):
        k=int(np.dot(v,nrm)); w=np.array(v)-k*t
        for i,c in enumerate(cl):
            z=np.linalg.lstsq(A,w-c,rcond=None)[0]
            if np.allclose(z,np.round(z)) : return i,k
        cl.append(w); return len(cl)-1,k
    for v in itertools.product(range(-3,4),repeat=3): cls(v)
    assert len(cl)==m,(len(cl),m)
    adj={(s,i):[] for s in range(46) for i in range(m)}
    for s in range(46):
        for i in range(m):
            for (u,d,_) in nb[s]:
                j,k=cls(cl[i]+np.array(d)); adj[s,i].append(((u,j),k))
    ht={(s,i):float(np.dot(frac[s],nrm)) for s,i in adj}   # hauteur ; couche ajoutee ensuite
    return m,adj,ht
def ordre(adj,ht,eps,rng):
    return sorted(adj,key=lambda a:(ht[a]+eps*rng.standard_normal(),a))
def largeur(adj,o):
    pos={a:i for i,a in enumerate(o)}; N=len(o)
    last={a:max([i for i in [pos[a]]]+[pos[b]+k*N for b,k in adj[a]]) for a in o}
    w=0
    for i in range(N): # frontiere apres l'etape i+N*L
        c=sum(1 for a in o for L in range(0,8) if pos[a]-L*N<=i<last[a]-L*N)
        w=max(w,c)
    return w,pos,last
def run(p1,p2,wmax=25):
    m,adj,ht=prepare(np.array(p1),np.array(p2)); rng=np.random.default_rng(0)
    best=None
    for tr in range(400):
        o=ordre(adj,ht,rng.choice([0,.02,.05,.1,.2]) if tr else 0,rng); w,pos,last=largeur(adj,o)
        if best is None or w<best[0]: best=(w,o,pos,last)
    # amelioration locale
    w,o,pos,last=best
    print('plan',p1,p2,'mailles/couche',m,'largeur',w,flush=True)
    if w>wmax: return None
    N=len(o)
    def couche(A,F,check=False):
        for i,a in enumerate(o):
            # voisins deja traites : (b,k) avec pos[b]+k*N < i ; aretes vers soi-meme translate : k<0
            for col in(0,1): pass
            nbs=[(pos[b]+k*N) for b,k in adj[a] if pos[b]+k*N<i]
            B=np.stack([A,A],axis=-1).astype(np.int16)
            for q_ in nbs:
                ax=F.index(q_); sh_=[1]*B.ndim; sh_[ax]=2; sh_[-1]=2
                B+=np.eye(2,dtype=np.int16).reshape(sh_)
            F=F+[i]
            z=[ax for ax,q_ in enumerate(F) if last[o[q_%N]]+(q_//N)*N<=i]
            if z: B=B.min(axis=tuple(z)); F=[q_ for ax,q_ in enumerate(F) if ax not in z]
            A=B
        return A,[q_-N for q_ in F]
    # frontiere initiale
    F=[pos[a]-L*N for a in o for L in range(1,8) if last[a]-L*N>-1]; F.sort()
    A=np.zeros((2,)*len(F),dtype=np.int16)
    def T(A):
        B,G=couche(A,list(F)); p=[G.index(x) for x in F]; return B.transpose(p)
    t0=time.time(); hist=[A]; mins=[0]
    for n in range(1,41):
        A=T(A); hist.append(A.copy()); mins.append(int(A.min()))
        if time.time()-t0>240: break
    n=len(hist)-1
    # lambda candidat : plus petite moyenne superadditive ; min_s T^n(0) croit comme n*lambda+O(1)
    cand=Fraction(mins[n]-mins[n//2],n-n//2)
    res=None
    for den in(1,2,3,4,5,6):
        for num in range(int(17*m*den)-2*den,21*m*den):
            la=Fraction(num,den)
            if abs(la-cand)>Fraction(1,3): continue
            phi=min_phi=None
            for k,H in enumerate(hist[:-1]):
                X=H.astype(np.int64)*den-num*k; phi=X if phi is None else np.minimum(phi,X)
            # T est (min,+)-lineaire : T(den*..)= calcule par composante -> T(phi)=min_k (T^{k+1}0 *den -num*k)
            Tphi=None
            for k in range(n):
                X=hist[k+1].astype(np.int64)*den-num*k; Tphi=X if Tphi is None else np.minimum(Tphi,X)
            if np.all(Tphi>=phi+num) and (res is None or la>res): res=la
    print('  min_s T^n(0), n=0..:',mins[:16],f'... couches {n}, {time.time()-t0:.0f}s')
    print('  borne inferieure certifiee par potentiel :',res,'par couche =',None if res is None else float(res/m),'par maille ; pente observee',float(cand/m),flush=True)
    return res
if __name__=='__main__':
    for p in eval(sys.argv[1]): run(*p,wmax=int(sys.argv[2]) if len(sys.argv)>2 else 24)
