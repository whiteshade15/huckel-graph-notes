import networkx as nx
from pot import Solver
s=Solver(nx.dodecahedral_graph()); r=s.solve()
print('dodécaèdre B3 =',r[0],'tuiles',len(set(s.tiles(r[1]))) if r[0]!='?' else '',flush=True)
print(r[1])
