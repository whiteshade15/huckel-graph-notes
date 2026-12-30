# Controle independant (autre methode que benz.c) : python3 controle.py HMAX
# - formes libres engendrees par ajout d'une cellule + forme canonique sous les 12 symetries
# - trous : remplissage du complementaire ; sommets = triangles de 3 cellules voisines
# - Kekule : couplage maximum (networkx)
import sys, networkx as nx
from networkx.algorithms.bipartite import hopcroft_karp_matching
HMAX=int(sys.argv[1])
D=[(1,0),(1,-1),(0,-1),(-1,0),(-1,1),(0,1)]   # ordre cyclique
def canon(cells):
    best=None
    for refl in (0,1):
        cur=[(r,q) for q,r in cells] if refl else list(cells)
        for _ in range(6):
            cur=[(-r,q+r) for q,r in cur]
            mq=min(cur); t=tuple(sorted((q-mq[0],r-mq[1]) for q,r in cur))
            if best is None or t<best: best=t
    return best
def holes(S):
    qs=[c[0] for c in S]; rs=[c[1] for c in S]
    q0,q1,r0,r1=min(qs)-1,max(qs)+1,min(rs)-1,max(rs)+1
    seen={(q0,r0)}; st=[(q0,r0)]
    while st:
        q,r=st.pop()
        for a,b in D:
            n=(q+a,r+b)
            if q0<=n[0]<=q1 and r0<=n[1]<=r1 and n not in S and n not in seen: seen.add(n); st.append(n)
    return (q1-q0+1)*(r1-r0+1)-len(S)-len(seen)>0
def analyse(S):
    V={}
    for (q,r) in S:
        for k in range(6):
            a=(q+D[k][0],r+D[k][1]); b=(q+D[(k+1)%6][0],r+D[(k+1)%6][1])
            v=frozenset(((q,r),a,b)); V[v]=sum(c in S for c in v)
    ni=sum(1 for v in V if V[v]==3)
    if len(V)%2: return ni,False
    G=nx.Graph(); G.add_nodes_from(V)
    vl=list(V)
    idx={}
    for v in vl:
        for pair in ((x,y) for x in v for y in v if x<y):
            idx.setdefault(pair,[]).append(v)
    for pair,vs in idx.items():
        if len(vs)==2 and (pair[0] in S or pair[1] in S): G.add_edge(vs[0],vs[1])
    m=nx.max_weight_matching(G,maxcardinality=True)
    return ni,2*len(m)==len(V)
level={canon([(0,0)])}
for h in range(1,HMAX+1):
    tot={};kek={};nh=0
    for c in level:
        S=set(c)
        if holes(S): nh+=1; continue
        ni,k=analyse(S)
        tot[ni]=tot.get(ni,0)+1
        if k: kek[ni]=kek.get(ni,0)+1
    print('h',h,'libres',len(level),'sanstrou',len(level)-nh,'| ni:(tous,Kekule)',{k:(tot[k],kek.get(k,0)) for k in sorted(tot)},flush=True)
    if h==HMAX: break
    nxt=set()
    for c in level:
        S=set(c)
        for (q,r) in c:
            for a,b in D:
                n=(q+a,r+b)
                if n not in S: nxt.add(canon(c+(n,)))
    level=nxt
