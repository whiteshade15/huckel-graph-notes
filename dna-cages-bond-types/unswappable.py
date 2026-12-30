"""Checks that no reconnection u->y, x->v of two disjoint edges uv, xy gives the graph back (dodecahedron, truncated icosahedron)."""
import networkx as nx, itertools, collections
from grands import D
def prof(G):   # isomorphism invariant: multiset of the distance distributions of the vertices
    return sorted(tuple(sorted(collections.Counter(d.values()).items())) for _,d in nx.all_pairs_shortest_path_length(G))
for name,G in (('dodecahedron',nx.dodecahedral_graph()),('truncated icosahedron',nx.convert_node_labels_to_integers(D['C60']()))):
    n=bad=0; p=prof(G)
    for (u,v),(x,y) in itertools.combinations(G.edges(),2):
        if {u,v}&{x,y}: continue
        for a,b in ((x,y),(y,x)):      # u->v, a->b   becomes   u->b, a->v
            n+=1
            if G.has_edge(u,b) or G.has_edge(a,v): continue   # double edge: not the simple graph G
            H=G.copy(); H.remove_edges_from([(u,v),(a,b)]); H.add_edges_from([(u,b),(a,v)]); bad+=prof(H)==p and nx.is_isomorphic(G,H)
    print(name,'reconnections',n,'giving the graph back',bad); assert bad==0
