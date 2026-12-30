import networkx as nx
from pot import Solver
for name,G,b in [('K4',nx.tetrahedral_graph(),3),('cube',nx.cubical_graph(),5),('octaèdre',nx.octahedral_graph(),4),('cuboctaèdre',nx.line_graph(nx.cubical_graph()),8),('icosaèdre',nx.icosahedral_graph(),9),('tétraèdre tronqué',nx.truncated_tetrahedron_graph(),8)]:
    s=Solver(G); r=s.solve(); print(name,'B3 =',r[0],'publié',b,'tuiles',len(set(s.tiles(r[1]))),flush=True)
