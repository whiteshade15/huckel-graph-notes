"""Tous les étiquetages optimaux (13 types) du dodécaèdre, à symétrie près. Énumération directe : centres = un recouvrement."""
import networkx as nx, itertools
from pot import Solver
s=Solver(nx.dodecahedral_graph(),log=False); G=s.G
def canon(L): return min(tuple(sorted(min(tuple(sorted((m[a],m[b]) for a,b in c)),tuple(sorted((m[b],m[a]) for a,b in c))) for c in L)) for m in s.auts)
def orb(sets):
    out=[];seen=set()
    for c in sets:
        k=min(tuple(sorted(m[x] for x in c)) for m in s.auts)
        if k not in seen: seen.add(k); out.append(set(c))
    return out
ind=lambda c:not any(G.has_edge(a,b) for a,b in itertools.combinations(c,2))
cand=set()
for size in (7,8):
    for I in orb([c for c in itertools.combinations(G,size) if ind(c)]):
        inn=[e for e in G.edges() if e[0] not in I and e[1] not in I]
        for o in itertools.product((0,1),repeat=len(inn)):
            st={c:[(c,w) for w in G[c] if w in I] for c in G if c not in I}
            for e,b in zip(inn,o): st[e[b]].append((e[b],e[1-b]))
            Ls=[[tuple(x) for x in st.values() if x]]
            if size==8:   # un centre coupé en deux
                Ls=[]
                for c in st:
                    for p in range(1,2**(len(st[c])-1)):
                        A=tuple(x for i,x in enumerate(st[c]) if p>>i&1); B=tuple(x for i,x in enumerate(st[c]) if not p>>i&1)
                        Ls.append([tuple(x) for d,x in st.items() if d!=c]+[A,B])
            for L in Ls:
                if len(L)<=13: cand.add(canon(L))
print('candidats à symétrie près',len(cand),flush=True)
good=[L for L in cand if s.check(L) is None]; print('étiquetages valides à 13 types, à symétrie près :',len(good)); print(sorted(good)[:3])
from collections import Counter
print(Counter(len(L) for L in good))
