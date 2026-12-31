# Nombre maximal d'arêtes d'un graphe à n sommets sans K_{2,3} (deux sommets ont au plus 2 voisins communs). CP-SAT.
import sys, itertools
from ortools.sat.python import cp_model
n=int(sys.argv[1]); extra=sys.argv[2:] 
m=cp_model.CpModel()
x={}
for i,j in itertools.combinations(range(n),2): x[i,j]=x[j,i]=m.NewBoolVar(f"x{i}_{j}")
for u,v in itertools.combinations(range(n),2):
    ys=[]
    for w in range(n):
        if w in (u,v): continue
        y=m.NewBoolVar(""); m.AddBoolAnd([x[u,w],x[v,w]]).OnlyEnforceIf(y); m.AddBoolOr([x[u,w].Not(),x[v,w].Not()]).OnlyEnforceIf(y.Not()); ys.append(y)
    m.Add(sum(ys)<=2)
# brisure de symétrie légère : degrés décroissants
deg=[sum(x[i,j] for j in range(n) if j!=i) for i in range(n)]
for i in range(n-1): m.Add(deg[i]>=deg[i+1])
E_=sum(x[i,j] for i,j in itertools.combinations(range(n),2))
m.Maximize(E_)
s=cp_model.CpSolver(); s.parameters.max_time_in_seconds=float(extra[0]) if extra else 600; s.parameters.num_workers=4
r=s.Solve(m); print(n,s.StatusName(r),s.ObjectiveValue(),s.BestObjectiveBound())
