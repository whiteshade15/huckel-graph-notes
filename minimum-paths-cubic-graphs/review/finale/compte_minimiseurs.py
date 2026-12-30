# Nombre de graphes extremaux non isomorphes : arbres cubiques a t sommets internes, feuilles colorees (0=B5, 1=B7, 2=D9).
import networkx as nx, itertools
def arbres(t):
    if t==0: return [nx.path_graph(2)]
    L=[nx.star_graph(3)]
    for _ in range(t-1):
        M=[]
        for T in L:
            for l in [v for v in T if T.degree(v)==1]:
                U=T.copy();n=len(U);U.add_edges_from([(l,n),(l,n+1)])
                if not any(nx.is_isomorphic(U,V) for V in M): M.append(U)
        L=M
    return L
nm=lambda a,b:a.get('c')==b.get('c')
for n in range(10,42,2):
    t,r=divmod(n-10,6); special=[] if r==0 else [1] if r==2 else ([1,1] if n>=32 else [2])
    G=[]
    for T in arbres(t):
        F=[v for v in T if T.degree(v)==1]
        for S in itertools.combinations(F,len(special)):
            U=T.copy(); nx.set_node_attributes(U,{v:(special[0] if v in S else 0) if v in F else 9 for v in U},'c')
            if not any(nx.is_isomorphic(U,V,node_match=nm) for V in G): G.append(U)
    print(n,len(G))
