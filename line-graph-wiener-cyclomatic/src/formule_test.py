"""Teste la formule de réduction : G = cœur H (degré min >= 2) + arbres pendants T_v.
Delta = W(L(G)) - W(G) ne dépend que de H, des tailles s_v et des sommes de profondeurs D_v,
et vaut Delta0(s) + lam * sum_v (D_v - (s_v - 1)).  Comparaison avec le calcul direct (networkx)."""
import random, itertools, networkx as nx
from math import comb

def delta_formule(H, s, D):
    nodes=list(H.nodes()); d=dict(nx.all_pairs_shortest_path_length(H))
    mH=H.number_of_edges(); t={v:s[v]-1 for v in nodes}; F={v:D[v]-t[v] for v in nodes}
    B={v:sum(min(d[v][a],d[v][b])+1 for a,b in H.edges()) for v in nodes}
    WLH=nx.wiener_index(nx.line_graph(H)) if mH>1 else 0
    x=WLH-sum(comb(s[v],2) for v in nodes)+sum(mH*F[v]+t[v]*B[v] for v in nodes)
    for u,v in itertools.combinations(nodes,2):
        duv=d[u][v]
        x+=t[u]*t[v]*(duv+1)+t[v]*F[u]+t[u]*F[v]-s[u]*s[v]*duv-s[v]*D[u]-s[u]*D[v]
    return x

def essai(rng):
    while True:
        nH=rng.randint(3,8); p=rng.uniform(0.3,0.8)
        H=nx.gnp_random_graph(nH,p,seed=rng.randint(0,10**9))
        if nx.is_connected(H) and min(dict(H.degree()).values())>=2: break
    G=H.copy(); s={}; D={}; nxt=nH
    for v in H.nodes():
        k=rng.choice([0,0,1,2,3,5,7]); s[v]=1+k; D[v]=0; depth={v:0}; verts=[v]
        for _ in range(k):
            par=rng.choice(verts); G.add_edge(par,nxt); depth[nxt]=depth[par]+1; D[v]+=depth[nxt]; verts.append(nxt); nxt+=1
    direct=nx.wiener_index(nx.line_graph(G))-nx.wiener_index(G)
    lam=H.number_of_edges()-nH+1
    f=delta_formule(H,s,D)
    d0=delta_formule(H,s,{v:s[v]-1 for v in H})
    lin=d0+lam*sum(D[v]-(s[v]-1) for v in H)
    return direct==f==lin, (direct,f,lin)

rng=random.Random(20270102)
bad=0
for i in range(3000):
    ok,val=essai(rng)
    if not ok: bad+=1; print("ECART",val)
print("essais 3000, ecarts",bad)
