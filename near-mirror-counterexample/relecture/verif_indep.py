#!/usr/bin/env python3
"""Verification independante (n'importe pas verif.py) : ne lit que la liste 'voisins' du JSON.
usage: verif_indep.py cage.json [i nb]   (i/nb : tranche pour paralleliser le coloriage)
Methode : couleurs = codes exacts (dictionnaire partage, pas de hash) raffines jusqu'a stabilite ;
isomorphismes par VF2 (networkx) entre toutes les paires (S,S') de meme profil stable."""
import json,sys,itertools,networkx as nx
from networkx.algorithms.isomorphism import GraphMatcher,categorical_node_match
from collections import defaultdict
sys.setrecursionlimit(10000)
adj=json.load(open(sys.argv[1]))['voisins']; n=len(adj); F=nx.Graph((i,j) for i,a in enumerate(adj) for j in a)
assert all(i in adj[j] for i,a in enumerate(adj) for j in a) and set(dict(F.degree()).values())=={3} and len(F)==n
assert nx.node_connectivity(F)==3
ok,P=nx.check_planarity(F); assert ok
seen=set(); faces=[]
for u,v in P.edges():
    if (u,v) not in seen: faces.append(P.traverse_face(u,v,seen))
sz=[len(f) for f in faces]; assert n-F.number_of_edges()+len(faces)==2 and sz.count(5)==12 and sz.count(6)==len(sz)-12
cnt=defaultdict(int)
for f in faces:
    if len(f)==5:
        for x in f: cnt[x]+=1
ipr=max(cnt.values())==1
aut=sum(1 for _ in GraphMatcher(F,F).isomorphisms_iter())
print(sys.argv[1],'n',n,'plan, 3-connexe, faces 5/6 :',sz.count(5),sz.count(6),'IPR',ipr,'|Aut| =',aut,flush=True)
tab={}
def code(x): return tab.setdefault(x,len(tab))
def stable(S):
    V=[v for v in range(n) if v not in S]; c={v:0 for v in V}; k=1
    while True:
        c={v:code((c[v],tuple(sorted(c[w] for w in adj[v] if w in c)))) for v in V}
        k2=len(set(c.values()))
        if k2==k and k>1: break        # arret : k est un invariant du graphe, donc l'arret est invariant
        k=k2
    return c
def run(k):
    G=defaultdict(list)
    for S in itertools.combinations(range(n),k):
        c=stable(S); G[tuple(sorted(c.values()))].append((S,c))
    res=[]; pairs=0
    for L in G.values():
        for S,c in L:
            A=F.subgraph(c).copy(); nx.set_node_attributes(A,c,'c')
            for S2,c2 in L:
                pairs+=1
                if S==S2 and len(set(c.values()))==len(c): continue     # couleurs toutes distinctes : seulement l'identite
                B=F.subgraph(c2).copy(); nx.set_node_attributes(B,c2,'c')
                for m in GraphMatcher(A,B,node_match=categorical_node_match('c',-1)).isomorphisms_iter():
                    if any(a!=b for a,b in m.items()): res.append((S,S2,m))
    return res,pairs,len(G)
def sens(m,x):
    r=list(P.neighbors_cw_order(x)); q=list(P.neighbors_cw_order(m[x])); t=[m[y] for y in r]
    return 1 if any(q[i:]+q[:i]==t for i in range(3)) else -1
for k in (1,2):
    res,pairs,cl=run(k); print(' deficience',k,': classes',cl,'paires testees par VF2',pairs,'non triviaux',len(res),flush=True)
    for S,S2,m in res:
        inv=all(m[m[x]]==x for x in m if m[x] in m); s=[sens(m,x) for x in m if all(y in m for y in adj[x])]
        print('  ',S,S2,'auto-inverse',inv,'sens',{t:s.count(t) for t in set(s)},'PRESQUE-MIROIR' if inv and set(s)=={-1} else 'pas un presque-miroir',flush=True)
