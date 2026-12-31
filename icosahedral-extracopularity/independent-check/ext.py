from g6 import g6decode
import itertools
for s in open('k23_12_30.g6'):
    n,adj,E=g6decode(s)
    deg=[bin(a).count('1') for a in adj]
    cn=[bin(adj[i]&adj[j]).count('1') for i in range(n) for j in range(i+1,n)]
    tri=sum(1 for a,b,c in itertools.combinations(range(n),3) if adj[a]>>b&1 and adj[b]>>c&1 and adj[a]>>c&1)
    # complement-of-graph: vertices at "distance" -- check if neighbourhoods are 5-cycles
    print(s.strip(),"deg",sorted(deg),"triangles",tri,"cn hist",{x:cn.count(x) for x in set(cn)})
