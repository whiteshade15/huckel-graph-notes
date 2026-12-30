"""C60, minoration : 38 types impossibles. Second contrôle, à partir des 39 certificats de relecture/c60_38_certificats.txt
(chacun revérifié ici), écrits pour c60_bas.cpp (recherche exhaustive, code distinct de celui du relecteur). Usage : voir c60_bas.sh"""
import networkx as nx, collections
from grands import D
R=[l.split('|') for l in open('relecture/c60_38_certificats.txt')]
G0=nx.convert_node_labels_to_integers(D['C60']())
# numérotation du relecteur : reconstruite depuis c60_formes (arêtes écrites dans relecture/c60_aretes.txt)
G=nx.Graph([tuple(map(int,l.split())) for l in open('relecture/c60_aretes.txt')]); assert nx.is_isomorphic(G,G0)
auts=list(nx.isomorphism.GraphMatcher(G,G).isomorphisms_iter()); assert len(auts)==120
cuts=set()
for r,a in R:
    r=list(map(int,r.split())); a=[tuple(map(int,x.split('>'))) for x in a.split()]; assert 1<=sum(r)<=59 and min(r)>=0
    A={frozenset(x) for x in a}; assert len(A)==len(a); bal=collections.Counter()
    for c,w in a: bal[c]+=r[c]-r[w]
    assert not any(bal.values()) and all(r[u]==r[v] for u,v in G.edges() if frozenset((u,v)) not in A)
    for f in auts: cuts.add(frozenset((f[c],f[w]) for c,w in a))
with open('/tmp/coupes.txt','w') as h:
    for f in auts: h.write('A '+' '.join(str(f[v]) for v in range(60))+'\n')
    for u,v in G.edges(): h.write(f'E {u} {v}\n')
    for q in cuts: h.write(f'C {len(q)} '+' '.join(f'{c} {w}' for c,w in sorted(q))+'\n')
print('coupes',len(cuts))
