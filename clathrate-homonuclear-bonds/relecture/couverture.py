"""Pour tous les sous-reseaux L d'indice <= Nmax : quel plan P inclus dans L a la plus petite largeur de transfert ?"""
import sys; Nmax=int(sys.argv[1]); sys.argv=['x','1']
from minimum import *; from transfert import prepare,ordre,largeur
import io,json
def plansig(p,q):  # sous-reseau plan canonique sous m-3
    best=None
    for perm in((0,1,2),(1,2,0),(2,0,1)):
        for s in itertools.product((1,-1),repeat=3):
            a=[s[j]*p[perm[j]] for j in range(3)];b=[s[j]*q[perm[j]] for j in range(3)]
            vs=sorted((sum(z*z for z in w),w) for w in {tuple(i*x+j*y for x,y in zip(a,b)) for i in range(-3,4) for j in range(-3,4)} if any(w))
            u=max(w for l,w in vs if l==vs[0][0]); r=[(l,w) for l,w in vs if any(np.cross(u,w))]; g=int(np.abs(np.cross(p,q)).sum())
            r=[(l,w) for l,w in r if int(np.abs(np.cross(u,w)).sum()) and np.allclose(np.abs(np.cross(u,w)),np.abs(np.cross(a,b)))]
            if not r: continue
            v=max(w for l,w in r if l==r[0][0]); 
            if best is None or (u,v)>best: best=(u,v)
    return best
W={}
def wid(P):
    if P not in W:
        m,adj,ht=prepare(np.array(P[0]),np.array(P[1])); rng=np.random.default_rng(1)
        W[P]=min(largeur(adj,ordre(adj,ht,e if k else 0,rng))[0] for e in(0,.05,.15) for k in range(15))
    return W[P]
res={}
for n in range(1,Nmax+1):
    cl={}
    for H in hnf(n): cl[signature(H)]=cl.get(signature(H),0)+1
    for H in sorted(cl):
        vs=[tuple(int(x) for x in np.array(c)@np.array(H)) for c in itertools.product(range(-3,4),repeat=3)]
        vs=sorted({v for v in vs if any(v)},key=lambda v:sum(x*x for x in v))[:26]
        Ps=set()
        for a,b in itertools.combinations(vs,2):
            c=np.cross(a,b)
            if np.any(c) and np.dot(c,c)<=9: Ps.add(plansig(a,b))
        Ps.discard(None)
        r=sorted((wid(P),P) for P in Ps); res[str((n,H))]=(cl[H],r[:4]); print(n,H,'x',cl[H],r[:2],flush=True)
json.dump(res,open('couverture.json','w'))
