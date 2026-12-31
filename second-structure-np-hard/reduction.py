"""Réduction : couverture exacte par triplets (chaque élément dans 3 triplets) -> graphe G et étiquetage lambda.
Tuile = Counter de bouts : (nom, +1) ou (nom, -1). Voir note.md. Usage : from reduction import build"""
import networkx as nx, collections
def equations(q,T):
    """T : 3q triplets de range(3q), chaque élément dans exactement 3. Rend la liste des équations (ensembles de variables)."""
    n=3*q; assert len(T)==n and all(len(set(t))==3 for t in T) and all(sum(i in t for t in T)==3 for i in range(n))
    E=[]
    for s in range(n):
        N=[('N',s,j) for j in range(6)]; W=('W',s)
        E+=[{W,N[0],N[1]},{W,N[2],N[3]},{W,N[4],N[5]}]+[{('P',s,0 if j<3 else 1),N[j]} for j in range(6)]
    for c in (0,1):                       # deux copies des équations d'éléments
        for i in range(n):
            a,b,d=[('N',s,3*c+sorted(T[s]).index(i)) for s in range(n) if i in T[s]]; u,v,g=('u',c,i),('v',c,i),('g',c,i)
            E+=[{a,b,u},{u,v},{u,v},{v,d,g}]
    K=nx.circular_ladder_graph(2*q) if q>1 else nx.complete_graph(4)   # graphe cubique connexe simple à 4q sommets, 6q arêtes
    assert nx.is_connected(K) and all(d==3 for _,d in K.degree()) and K.order()==4*q
    for (x,y),(c,i) in zip(sorted(map(sorted,K.edges())),[(c,i) for c in (0,1) for i in range(n)]): E+=[{('g',c,i),('m',x)},{('g',c,i),('m',y)}]
    return E
def build(q,T):
    E=equations(q,T); V=sorted(set().union(*E)); inc={v:[i for i,e in enumerate(E) if v in e] for v in V}; L=len(E)
    assert all(len(x)==3 for x in inc.values()) and len({tuple(x) for x in inc.values()})==len(V) and len(V)==49*q and L==63*q
    tiles={}
    for v in V: tiles['S',v]=collections.Counter({(('x',i),-1):1 for i in inc[v]})
    for i,e in enumerate(E):
        tiles['E',i]=collections.Counter({(('x',i),1):len(e),(('c',i),1):1})
        tiles['Q',i]=collections.Counter({(('c',i),-1):1,**({(('e',i),1):1} if i<L-1 else {}),**({(('e',i-1),-1):1} if i else {})})
    return V,E,inc,tiles
def graph(cnt,V,E,inc):
    """graphe (multigraphe) formé quand chaque tuile E, Q sert une fois et S_v sert cnt[v] fois"""
    G=nx.MultiGraph(); L=len(E); G.add_edges_from((('Q',i),('Q',i+1)) for i in range(L-1)); G.add_edges_from((('E',i),('Q',i)) for i in range(L))
    for v in V:
        for k in range(cnt[v]): G.add_edges_from((('S',v,k),('E',i)) for i in inc[v])
    return G
