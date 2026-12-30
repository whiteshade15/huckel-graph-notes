# reseaux duals des phases de Frank-Kasper : sommets = tetraedres de Delaunay periodique ; independance par supercellule
import numpy as np, itertools, sys
from scipy.spatial import Delaunay
from ortools.sat.python import cp_model
def dual(L,pts):
    L=np.array(L,float); pts=np.array(pts)%1; n=len(pts); R=range(-2,3)
    P=[];ID=[]
    for t in itertools.product(R,R,R):
        for i,x in enumerate(pts): P.append((x+t)@L); ID.append((i,t))
    D=Delaunay(np.array(P)+1e-9*np.random.RandomState(0).rand(len(P),3))
    def key(S):
        v=[ID[s] for s in S]; m=min(v); 
        # translation canonique : le sommet minimal en indice puis cellule
        best=None
        for (i,t) in v:
            w=tuple(sorted((j,tuple(np.subtract(u,t))) for j,u in v))
            if best is None or w<best[0]: best=(w,t)
        return best
    rep={};edges=set();q=[]
    c=[key(S) for S in D.simplices]
    ok=[max(abs(x) for s in S for x in ID[s][1])<=1 for S in D.simplices]
    ids={}
    for k,o in zip(c,ok):
        if o: ids.setdefault(k[0],len(ids))
    for a,(k,o) in enumerate(zip(c,ok)):
        if not o or k[1]!=(0,0,0): continue
        for b in D.neighbors[a]:
            kb=c[b]; edges.add((ids[k[0]],ids[kb[0]],tuple(int(z) for z in kb[1])))
    return len(ids),edges
def alpha(n,E,s,tl=60):
    m=cp_model.CpModel(); X={(v,t):m.NewBoolVar('') for v in range(n) for t in itertools.product(*map(range,s))}
    for (u,v,d) in E:
        for t in itertools.product(*map(range,s)):
            t2=tuple((a+b)%c for a,b,c in zip(t,d,s)); 
            if (u,t)<(v,t2): m.AddBoolOr([X[u,t].Not(),X[v,t2].Not()])
    m.Maximize(sum(X.values())); S=cp_model.CpSolver(); S.parameters.max_time_in_seconds=tl; S.parameters.num_workers=2
    r=S.Solve(m); return S.ObjectiveValue(),S.BestObjectiveBound(),len(X)
A15=(np.eye(3),[(0,0,0),(.5,.5,.5),(.25,0,.5),(.75,0,.5),(.5,.25,0),(.5,.75,0),(0,.5,.25),(0,.5,.75)])
fcc=np.array([[0,.5,.5],[.5,0,.5],[.5,.5,0]])
def prim(c): return [tuple(np.array(x)@np.linalg.inv(fcc)) for x in c]
C15=(fcc,prim([(.125,.125,.125),(.875,.875,.875),(.5,.5,.5),(.5,.25,.25),(.25,.5,.25),(.25,.25,.5)]))
if __name__=="__main__":
    for nm,(L,p) in [("A15",A15),("C15",C15)]:
        n,E=dual(L,p); print(nm,n,len(E)/n,flush=True)
        for s in [(1,1,1),(2,1,1),(2,2,1),(2,2,2)]:
            r=alpha(n,E,s,20); print(s,r,r[0]/r[2],r[1]/r[2],flush=True)
