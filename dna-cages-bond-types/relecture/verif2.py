"""Relecture : (a) le pot affiche dans note.md, refait en Python pur ; (b) comparaison avec verif.cpp ; (c) certificat a la main par supports ;
(d) meilleure borne donnee par le theoreme 3.2 de arXiv 2502.03716. N'importe rien de l'auteur."""
import re,itertools,ast,math
import networkx as nx, numpy as np
from fractions import Fraction
D=nx.dodecahedral_graph()
txt=open('../note-fr.md').read(); line=[l for l in txt.splitlines() if l.startswith('a : 0→1')][0]
L=[[tuple(map(int,p.split('→'))) for p in x.split(':')[1].strip(' .').split(', ')] for x in line.split(';')]
assert len(L)==13 and {frozenset(a) for c in L for a in c}=={frozenset(e) for e in D.edges()} and sum(map(len,L))==30
G2=nx.Graph([(i,(i+1)%10) for i in range(10)]+[(i,10+i) for i in range(10)]+[(10+i,10+(i+2)%10) for i in range(10)])
assert nx.is_isomorphic(D,G2); print('graphe affiche = dodecaedre (egalite des aretes), GP(10,2) isomorphe')
auts=[g for g in nx.isomorphism.GraphMatcher(D,D).isomorphisms_iter()]; f=next(nx.isomorphism.GraphMatcher(G2,D).isomorphisms_iter())
def nrm(L): return frozenset(min(tuple(sorted(c)),tuple(sorted((b,a) for a,b in c))) for c in L)
def orbit(L): return {nrm([[(m[a],m[b]) for a,b in c] for c in L]) for m in auts}
mine=[]
for l in open('dodeca.txt'):
    if l.startswith('valide'): mine.append([[tuple(int(x) for x in a.split('>')) for a in c.split(',') if a] for c in l.split(' :')[1].split()])
R=[orbit([[(f[a],f[b]) for a,b in c] for c in M]) for M in mine]; assert len(R)==14 and all(len(r)==120 for r in R) and all(not(R[i]&R[j]) for i in range(14) for j in range(i))
print('pot affiche : orbite no',[i for i,r in enumerate(R) if nrm(L) in r])
aut3=ast.literal_eval([l for l in open('../dodeca_tous.txt') if l.startswith('[(')][0]); print('trois premiers de dodeca_tous.txt : orbites',[[i for i,r in enumerate(R) if nrm(x) in r] for x in aut3])
opt=ast.literal_eval([l for l in open('../dodeca.txt') if l.startswith('[(')][0]); print('optimum de dodeca.txt : orbite',[i for i,r in enumerate(R) if nrm(opt) in r])
def tiles(L):
    z=[[0]*len(L) for _ in range(20)]
    for i,c in enumerate(L):
        for a,b in c: z[a][i]+=1; z[b][i]-=1
    return z
# (a) DFS guide par la demande, total <=20 : toutes les solutions equilibrees non nulles
def sols(L,N=20):
    z=tiles(L); assert len(set(map(tuple,z)))==20
    seen=set(); out=[]; st=[tuple(int(i==j) for i in range(20)) for j in range(20)]; seen=set(st)
    while st:
        r=st.pop(); b=[sum(r[v]*z[v][l] for v in range(20) if r[v]) for l in range(len(L))]; need=sum(map(abs,b))
        if not need:
            out.append(r)
            if sum(r)<N: # prolonger une solution : ajouter n'importe quoi
                for v in range(20):
                    q=r[:v]+(r[v]+1,)+r[v+1:]
                    if q not in seen: seen.add(q); st.append(q)
            continue
        if need>3*(N-sum(r)): continue
        l=max(range(len(L)),key=lambda l:abs(b[l]))
        for v in range(20):
            if z[v][l]*b[l]<0:
                q=r[:v]+(r[v]+1,)+r[v+1:]
                if q not in seen: seen.add(q); st.append(q)
    return out,len(seen)
o,k=sols(L); print('pot affiche, DFS Python : solutions equilibrees de total <=20 :',o,'etats',k)
# centres
for i,M in enumerate(mine):
    cen=[]
    for c in M:
        s=set.intersection(*[set(a) for a in c]); assert len(s)==1; cen+=list(s)
    C=sorted(set(cen)); I=[v for v in range(20) if v not in C]
    # (c) supports : S non vide, tout bout de chaque tuile a son complementaire dans S
    z=np.array(tiles(M)); ok=np.ones(1<<20,bool); X=np.arange(1<<20)
    for l in range(13):
        p=sum(1<<v for v in range(20) if z[v][l]>0); q=sum(1<<v for v in range(20) if z[v][l]<0)
        ok&=((X&p)>0)==((X&q)>0)
    ok[0]=False; S=X[ok]; cm=sum(1<<v for v in C); miss=((S&cm)!=cm).sum()
    A=np.array([[int(G2.has_edge(v,c)) for c in C] for v in I]); rk=np.linalg.matrix_rank(A)
    print(f'pot {i}: centres distincts {len(C)}, supports possibles {len(S)}, sans tous les centres {miss}, voisinages de I : rang {rk}/{len(I)}, aretes entre centres {G2.subgraph(C).number_of_edges()}, comp. {sorted(len(x) for x in nx.connected_components(G2.subgraph(C)))}, tuile triple-centre {sum(len(c)==3 for c in M)}, max bouts identiques {abs(z).max()}')
# (d) theoreme 3.2 : recouvrement K, induit 2-arete-connexe, voisinages (distincts) lineairement independants
for s in range(8,2,-1):
    n=0;g=0
    for I in itertools.combinations(range(20),s):
        if any(D.has_edge(a,b) for a,b in itertools.combinations(I,2)): continue
        n+=1; K=[v for v in D if v not in I]; H=D.subgraph(K)
        if H.number_of_edges()>=len(K) and nx.is_connected(H) and not nx.has_bridges(H):
            if np.linalg.matrix_rank(np.array([[int(D.has_edge(v,c)) for c in K] for v in I]))==s: g+=1
    print(f'|K|={20-s}: independants {n}, conditions du th. 3.2 remplies {g}')
    if g: break
