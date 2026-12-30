# La table T du fichier Lean = cage128A.json ? L'ordre cyclique est-il celui du plongement (networkx) ?
import re,json,networkx as nx
L=open('../lean/NearMirror.lean').read(); T=int(re.search(r'def T : Nat := (\d+)',L).group(1))
R=[[(T>>(8*(3*x+i)))%256 for i in range(3)] for x in range(128)]
adj=json.load(open('../scripts/cage128A.json'))['voisins']
print('memes voisins:',all(sorted(R[x])==sorted(adj[x]) for x in range(128)),'bits au-dela:',T>>(8*384))
ok,P=nx.check_planarity(nx.Graph((i,j) for i,a in enumerate(adj) for j in a))
def c(a): i=a.index(min(a)); return a[i:]+a[:i]
s={ (c(R[x])==c(list(P.neighbors_cw_order(x)))) for x in range(128)}; print('sens relatif au plongement (doit etre constant):',s)
phi=int(re.search(r'def phiTable : Nat := (\d+)',L).group(1)); f=[(phi>>(8*x))%256 for x in range(128)]
print('phi permutation:',sorted(f)==list(range(128)),'liaisons cassees:',[(x,y) for x in range(128) for y in adj[x] if x<y and f[y] not in adj[f[x]]])
