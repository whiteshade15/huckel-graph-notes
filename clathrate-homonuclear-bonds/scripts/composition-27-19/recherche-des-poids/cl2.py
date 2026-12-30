import sys,itertools; sys.path.insert(0,'./'); from clath import *
import numpy as np
from scipy.optimize import linprog
n,E=dual(*A15)
# relier aux cellules : recalcul des tetraedres avec leurs sommets A15
def tets(L,pts):
    L=np.array(L,float); pts=np.array(pts)%1; R=range(-2,3); P=[];ID=[]
    for t in itertools.product(R,R,R):
        for i,x in enumerate(pts): P.append((x+t)@L); ID.append((i,t))
    D=Delaunay(np.array(P)+1e-9*np.random.RandomState(0).rand(len(P),3)); T=set()
    for S in D.simplices:
        v=[ID[s] for s in S]
        if max(abs(x) for (i,t) in v for x in t)<=1: T.add(frozenset(v))
    return T
T=tets(*A15)
def adj(a,b): return len(a&b)==3
cells={}
for t in T:
    for c in t: cells.setdefault(c,set()).add(t)
nb={t:[u for u in T if adj(t,u)] for t in T}
def typ(t):
    cn=[c[0] for c in t if c[0]<2]
    if not cn: return 'c'
    d=[c for c in t if c[0]<2][0]
    ext=[u for u in nb[t] if d not in u]
    return ('i' if ext and any(c[0]<2 for c in ext[0]) else 'k') 
O=(0,0,0)
def patch(cs):
    s=set()
    for c in cs: s|=cells[c]
    return sorted(s,key=lambda t:sorted(t))
size={'c':6,'i':16,'k':24}
def bound(S,it=400):
    ty=[typ(t) for t in S]; N=len(S); ed=[(i,j) for i in range(N) for j in range(i) if adj(S[i],S[j])]
    from collections import Counter
    print(N,len(ed),Counter(ty),end=' ')
    A=[];b=[]
    Aeq=[[1.0*(x==y) for x in ty]+[0] for y in size if y in ty]; beq=[size[y] for y in size if y in ty]
    if len(beq)<3: print('types manquants',end=' ')
    m=cp_model.CpModel(); X=[m.NewBoolVar('') for _ in S]
    for i,j in ed: m.AddBoolOr([X[i].Not(),X[j].Not()])
    w=None
    A=[[1]*N+[-1]]; b=[0] # borne initiale faible
    best=1e9
    for k in range(it):
        r=linprog([0]*N+[1],A_ub=A,b_ub=b,A_eq=Aeq,b_eq=beq,bounds=[(-10,30)]*N+[(None,None)],method='highs')
        w=r.x[:N]; W=[int(round(x*100000)) for x in w]
        m.Maximize(sum(a*x for a,x in zip(W,X))); s=cp_model.CpSolver(); s.parameters.num_workers=2; s.parameters.max_time_in_seconds=20
        s.Solve(m); v=s.ObjectiveValue()/1e5; best=min(best,v)
        if v<=r.x[N]+1e-3: break
        A.append([s.Value(x) for x in X]+[-1]); b.append(0)
    print('LP',round(r.x[N],4),'borne',round(best,4),'iter',k,flush=True); return w
def near(c):
    s=set()
    for t in cells[c]: s|=set(t)
    return s-{c}
if __name__=="__main__":
    a=(0,O); c=(2,O); print(len(cells[a]),len(cells[c]))
    bound(patch([a])+[]); bound(patch([c]))
    cn=near(c); prs={}
    for d in cn: prs.setdefault((d[0]<2,len(cells[c]&cells[d])),d)
    for k,d in prs.items(): print(k); bound(patch([c,d]))
