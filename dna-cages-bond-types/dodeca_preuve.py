"""Dodécaèdre, minoration B3 >= 13, sans solveur : vérifie les faits utilisés dans la preuve de note.md."""
import networkx as nx, itertools
G=nx.dodecahedral_graph(); A=[(u,v) for u,v in G.edges()]; n5=0
def iso(H): return nx.faster_could_be_isomorphic(H,G) and nx.is_isomorphic(H,G)
# 1. aucun échange entre deux arêtes disjointes ne redonne un dodécaèdre
for (u,v),(x,y) in itertools.product(A,A+[(b,a) for a,b in A]):
    if len({u,v,x,y})<4: continue
    H=G.copy(); H.remove_edges_from([(u,v),(x,y)])
    if H.has_edge(u,y) or H.has_edge(x,v): continue      # arête double
    H.add_edges_from([(u,y),(x,v)]); assert not iso(H)
# 2. ensembles indépendants de taille 8 : 5, équivalents ; aucun de taille 9
ind=lambda c:not any(G.has_edge(a,b) for a,b in itertools.combinations(c,2))
I=[set(c) for c in itertools.combinations(G,8) if ind(c)]; assert len(I)==5 and not any(ind(c) for c in itertools.combinations(G,9))
# 3. pour chacun : tout autre sommet a exactement 2 voisins dans I, et le graphe « deux voisins d'un même centre » est biparti connexe (un cube)
for W in I:
    Q=nx.Graph()
    for c in G:
        if c not in W: a,b=[w for w in G[c] if w in W]; Q.add_edge(a,b)
    assert nx.is_isomorphic(Q,nx.cubical_graph())
assert min(len(c) for c in nx.cycle_basis(G))>=5 and nx.girth(G)==5
print('minoration : tous les faits sont vérifiés')
