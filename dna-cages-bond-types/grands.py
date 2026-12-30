import networkx as nx, sys
from pot import Solver
def trunc(G):
    """tronque un polyèdre simple plongé : sommets (v,w), arêtes (v,w)-(w,v) et voisins cycliques autour de v"""
    ok,emb=nx.check_planarity(G); H=nx.Graph()
    for v in G:
        nb=list(emb.neighbors_cw_order(v))
        for i,w in enumerate(nb): H.add_edge((v,w),(w,v)); H.add_edge((v,w),(v,nb[(i+1)%len(nb)]))
    return H
def c24():
    G=nx.Graph(); 
    for i in range(6): G.add_edges_from([(('a',i),('a',(i+1)%6)),(('d',i),('d',(i+1)%6)),(('a',i),('b',i)),(('d',i),('c',i)),(('b',i),('c',i)),(('c',i),('b',(i+1)%6))])
    return G
D={'C24':c24,'C60':lambda:trunc(nx.icosahedral_graph()),'dodecaedre_tronque':lambda:trunc(nx.dodecahedral_graph()),
   'cuboctaedre_tronque':lambda:trunc(nx.line_graph(nx.cubical_graph()))}
if __name__=='__main__':
    # note : la troncature du cuboctaèdre a la bonne combinatoire (4.6.8)
    s=Solver(D[sys.argv[1]]()); s.many=12; r=s.solve(limit=float(sys.argv[2])); print(sys.argv[1],'B3 =',r[0]); print(r[1])
    if r[0]!='?': print('tuiles',len(set(s.tiles(r[1]))),'solutions de taille n :',s.nsol)
