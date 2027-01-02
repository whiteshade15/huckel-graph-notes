"""Pour chaque ligne « n nH T S X graph6 » de coeurs.c : retrouve une répartition t_v,
construit un graphe G explicite (balais enracinés) et vérifie W(L(G)) = W(G) avec networkx.
Usage : python3 -I construit.py lam fichier"""
import sys, itertools, networkx as nx
from math import comb
lam=int(sys.argv[1])
def balai(s, D):
    """arbre enraciné à s sommets, somme des profondeurs D (s-1 <= D <= C(s,2)) : chemin de longueur a + feuilles"""
    for a in range(0, s):
        k=s-1-a; base=a*(a+1)//2
        lo, hi = base+k, base+k*(a+1)
        if a==0: lo=hi=k
        if lo<=D<=hi:
            r=D-base-k if a>0 else 0   # profondeur supplémentaire à répartir, chaque feuille entre 1 et a+1
            T=nx.Graph(); T.add_node(0)
            for i in range(1,a+1): T.add_edge(i-1,i)
            nxt=a+1
            for j in range(k):
                extra=min(r,a); r-=extra          # feuille de profondeur 1+extra, attachée au sommet extra du chemin
                T.add_edge(extra,nxt); nxt+=1
            assert r==0
            return T
    raise ValueError
def compositions(T, parts):
    if parts==1: yield (T,); return
    for t in range(T+1):
        for rest in compositions(T-t, parts-1): yield (t,)+rest
ok=0; total=0; exemples=[]
for line in open(sys.argv[2]):
    n,nH,T,S,X,g6=line.split(); n,nH,T,S,X=map(int,(n,nH,T,S,X))
    H=nx.from_graph6_bytes(g6.encode()); total+=1
    d=dict(nx.all_pairs_shortest_path_length(H))
    A={v:sum(min(d[v][a],d[v][b])+1 for a,b in H.edges())-(nH-1)-sum(d[v].values()) for v in H}
    found=None
    for t in compositions(T,nH):
        if sum(t[v]*A[v] for v in range(nH))==S and sum(comb(x,2) for x in t)>=X: found=t; break
    if found is None: print("pas de repartition", line); continue
    # répartir X : D_v - t_v = x_v, 0 <= x_v <= C(t_v,2)
    rest=X; G=H.copy(); nxt=nH
    for v in range(nH):
        tv=found[v]; xv=min(rest, comb(tv,2)); rest-=xv
        if tv==0: continue
        Tr=balai(tv+1, tv+xv)
        mp={0:v}
        for u in Tr.nodes():
            if u!=0: mp[u]=nxt; nxt+=1
        G.add_edges_from((mp[a],mp[b]) for a,b in Tr.edges())
    assert rest==0 and G.number_of_nodes()==n and G.number_of_edges()==n+lam-1
    W=nx.wiener_index(G); WL=nx.wiener_index(nx.line_graph(G))
    if W==WL: ok+=1; exemples.append((n,nx.to_graph6_bytes(G,header=False).decode().strip(),W))
    else: print("ECHEC",line,W,WL)
print("configurations",total,"graphes construits et verifies",ok)
for e in exemples[:5]: print("exemple n=%d g6=%s W=W(L)=%d"%e)
