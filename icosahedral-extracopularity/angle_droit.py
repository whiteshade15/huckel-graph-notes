# Angle de 90 degrés. Les points se groupent en droites (1 ou 2 points antipodaux par droite).
# Deux droites distinctes ont au plus une droite orthogonale commune (leur produit vectoriel) : graphe des droites sans C4.
# Paires orthogonales de points = somme sur les arêtes ab du graphe des droites de w_a*w_b, w in {1,2}, somme des w = k.
import sys, itertools
from ortools.sat.python import cp_model
def best(k,T=60):
    out=[]
    for d in range(0,k//2+1):          # d droites doublées
        l=k-d
        m=cp_model.CpModel(); e={}
        for a,b in itertools.combinations(range(l),2): e[a,b]=e[b,a]=m.NewBoolVar("")
        for a,b in itertools.combinations(range(l),2):
            ys=[]
            for c in range(l):
                if c in (a,b): continue
                y=m.NewBoolVar(""); m.AddMultiplicationEquality(y,[e[a,c],e[b,c]]); ys.append(y)
            m.Add(sum(ys)<=1)
        w=[2]*d+[1]*(l-d)
        m.Maximize(sum(w[a]*w[b]*e[a,b] for a,b in itertools.combinations(range(l),2)))
        s=cp_model.CpSolver(); s.parameters.max_time_in_seconds=T; s.parameters.num_workers=4
        r=s.Solve(m); out.append((d,l,s.StatusName(r),int(s.ObjectiveValue()),int(s.BestObjectiveBound())))
    return out
for k in range(8,13):
    res=best(k); print(k,max(r[4] for r in res),res,flush=True)
