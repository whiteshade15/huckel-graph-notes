# Existe-t-il un graphe à 12 sommets, sans K_{2,3}, avec au moins E arêtes ? (CP-SAT, preuve d'infaisabilité)
import sys, itertools
from ortools.sat.python import cp_model
n=int(sys.argv[1]); E=int(sys.argv[2]); T=float(sys.argv[3])
m=cp_model.CpModel(); x={}
for i,j in itertools.combinations(range(n),2): x[i,j]=x[j,i]=m.NewBoolVar(f"x{i}_{j}")
for u,v in itertools.combinations(range(n),2):
    ys=[]
    for w in range(n):
        if w in (u,v): continue
        y=m.NewBoolVar(""); m.AddMultiplicationEquality(y,[x[u,w],x[v,w]]); ys.append(y)
    m.Add(sum(ys)<=2)
deg=[sum(x[i,j] for j in range(n) if j!=i) for i in range(n)]
for i in range(n-1): m.Add(deg[i]>=deg[i+1])
# brisure de symétrie : degrés triés par ordre décroissant
m.Add(sum(x[i,j] for i,j in itertools.combinations(range(n),2))>=E)
s=cp_model.CpSolver(); s.parameters.max_time_in_seconds=T; s.parameters.num_workers=4
r=s.Solve(m); print(n,E,s.StatusName(r),flush=True)
if r in (cp_model.FEASIBLE,cp_model.OPTIMAL):
    print([ (i,j) for i,j in itertools.combinations(range(n),2) if s.Value(x[i,j])])
