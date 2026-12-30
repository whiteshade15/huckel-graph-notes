"""Contrôle séparé (HiGHS, sans pot.py ni OR-Tools) de l'étiquetage à 39 types du C60 : c60_39.txt."""
import highspy, networkx as nx, re, itertools
s=[l for l in open('c60_39.txt') if l.startswith('k <=')][0]; k,L=eval(s[s.index('(39'):])
from collections import Counter
n=60; E=[a for c in L for a in c]; G=nx.Graph(E); assert len(L)==39 and len(E)==90==G.number_of_edges() and all(d==3 for _,d in G.degree())
# C60 : cubique, planaire, 12 pentagones et 20 hexagones, pentagones disjoints (graphe 3-connexe, donc plongement unique)
ok,emb=nx.check_planarity(G); assert ok and nx.node_connectivity(G)==3
F=[];seen=set()
for u,v in emb.edges():
    if (u,v) not in seen: F.append(emb.traverse_face(u,v,seen))
assert Counter(map(len,F))=={5:12,6:20} and len({v for f in F if len(f)==5 for v in f})==60
assert all(len({a for a,_ in c})==1 or len({b for _,b in c})==1 for c in L)   # étoiles
T=[Counter() for _ in range(n)]
for i,c in enumerate(L):
    for a,b in c: T[a][i]+=1; T[b][i]-=1
assert len({tuple(sorted(t.items())) for t in T})==60
def solve(cons,sense):
    h=highspy.Highs(); h.setOptionValue('output_flag',False); h.setOptionValue('mip_feasibility_tolerance',1e-9)
    for v in range(n): h.addVar(0,60); h.changeColIntegrality(v,highspy.HighsVarType.kInteger); h.changeColCost(v,sense)
    for i in range(39): J=[v for v in range(n) if T[v][i]]; h.addRow(0,0,len(J),J,[float(T[v][i]) for v in J])
    for lo,hi,J in cons: h.addRow(lo,hi,len(J),J,[1.0]*len(J))
    h.run(); st=h.getModelStatus(); return st,h.getInfo().objective_function_value
print('plus petit nombre de tuiles :',solve([(1,1e9,list(range(n)))],1))
# autre solution de taille 60 : elle contiendrait une tuile absente
bad=[v for v in range(n) if solve([(60,60,list(range(n))),(0,0,[v])],0)[0]!=highspy.HighsModelStatus.kInfeasible]
print('tuiles qu\'une solution de taille 60 pourrait omettre :',bad)
