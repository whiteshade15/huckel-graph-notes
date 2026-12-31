"""Contrôle de la réduction sur toutes sortes d'instances. Sortie attendue : teste.txt. pip install ortools networkx"""
import random, itertools, collections, networkx as nx
from ortools.sat.python import cp_model
from reduction import build, graph
random.seed(2); stat=collections.Counter()
def inst(q):
    n=3*q
    while True:
        P=[random.sample(range(n),n) for _ in range(3)]; T=[(P[0][i],P[1][i],P[2][i]) for i in range(n)]
        if all(len(set(t))==3 for t in T): return T
def solve(V,E,tiles,mode,N):
    m=cp_model.CpModel(); r={t:m.NewIntVar(0,4*N,str(t)) for t in tiles}; bal=collections.defaultdict(list)
    for t,c in tiles.items():
        for (lab,s),k in c.items(): bal[lab].append(s*k*r[t])
    for x in bal.values(): m.Add(sum(x)==0)
    if mode=='min': m.Add(sum(r.values())>=1); m.Minimize(sum(r.values()))
    else:      # une solution de taille N, différente de « chaque tuile une fois »
        m.Add(sum(r.values())==N); D=[]
        for t in r: b=m.NewBoolVar(''); m.Add(r[t]!=1).OnlyEnforceIf(b); D.append(b)
        m.AddBoolOr(D)
    s=cp_model.CpSolver(); s.parameters.num_workers=4; st=s.Solve(m); assert st in (cp_model.OPTIMAL,cp_model.FEASIBLE,cp_model.INFEASIBLE)
    return None if st==cp_model.INFEASIBLE else {t:s.Value(r[t]) for t in r}
def twins(G):
    c=collections.Counter(frozenset(G[v]) for v in G); return any(k>1 for k in c.values())
for q,reps in ((1,1),(2,25),(3,40),(4,25),(5,15)):
    for _ in range(reps):
        T=[(0,1,2)]*3 if q==1 else inst(q)
        V,E,inc,tiles=build(q,T); N=len(tiles); assert N==175*q
        G=graph(collections.Counter(V),V,E,inc); S=nx.Graph(G); assert S.number_of_edges()==G.number_of_edges() and nx.is_connected(G) and max(d for _,d in G.degree())==4 and not twins(S)
        assert len({frozenset(t.items()) for t in tiles.values()})==N
        cover=any(sorted(x for t in c for x in T[t])==list(range(3*q)) for c in itertools.combinations(range(3*q),q))
        assert sum(solve(V,E,tiles,'min',N).values())==N
        o=solve(V,E,tiles,'other',N); assert (o is not None)==cover
        if o:
            H=graph({v:o['S',v] for v in V},V,E,inc); assert all(o['E',i]==o['Q',i]==1 for i in range(len(E))) and H.order()==N and twins(nx.Graph(H))
            sel=[s for s in range(3*q) if o['S',('W',s)]==3]; assert sorted(x for s in sel for x in T[s])==list(range(3*q))   # la couverture se lit sur H
        stat[q,cover]+=1
print('instances (q, couverture exacte ?) :',dict(sorted(stat.items()))); print('toutes les vérifications passent')
