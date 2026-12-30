"""Controles de la minoration : (1) relit c60_38_certificats.txt et l'eprouve sur des etiquetages aleatoires a <=38 classes, sans dpll ni solveur ;
(2) temoin negatif : aucune coupe ne doit toucher l'etiquetage valide a 39 types ; (3) preuve a la main de section 4."""
import random,itertools,networkx as nx
G=nx.Graph();S=[]
for l in open('/tmp/ens22.txt'):
    p=l.split()
    if p[0]=='E': G.add_edge(int(p[1]),int(p[2]))
    else: S.append(int(p[2]))
auts=list(nx.isomorphism.GraphMatcher(G,G).isomorphisms_iter()); assert len(auts)==120
base=[]
for l in open('c60_38_certificats.txt'):
    r,a=l.split('|'); r=list(map(int,r.split())); a=[tuple(map(int,x.split('>'))) for x in a.split()]; assert 1<=sum(r)<=59 and min(r)>=0
    bal={}
    for c,w in a: assert G.has_edge(c,w); bal[c]=bal.get(c,0)+r[w]-r[c]     # un seul groupe par centre
    A={frozenset(e) for e in a}; assert len(A)==len(a) and all(v==0 for v in bal.values()); assert all((frozenset(e) in A)==(r[e[0]]!=r[e[1]]) for e in G.edges()); base.append((r,a))
im={}
for r,a in base:
    for f in auts:
        k=frozenset((f[c],f[w]) for c,w in a); im[k]=1
print('certificats',len(base),'images',len(im)); im=sorted(im,key=len)
random.seed(5); by={22:[],23:[],24:[]}
for u in S: by[bin(u).count('1')].append(u)
need=0
def refute(ban,own):
    for i,k in enumerate(im):
        if all(own.get(frozenset(a))==a[0] and a not in ban for a in k): return True
    return False
for t in range(30000):
    z=random.choice((22,23,24)); I={v for v in range(60) if random.choice([1])and 0} if 0 else None; u=random.choice(by[z]); I={v for v in range(60) if u>>v&1}
    own={frozenset(e):(e[1] if e[0] in I else e[0] if e[1] in I else random.choice(e)) for e in G.edges()}
    arcs=[(c,w) for c in G if c not in I for w in G[c]]; ban=set(random.sample(arcs,z-22)); assert refute(ban,own); need+=1
print('etiquetages aleatoires a <=38 classes, tous refutes :',need)
s=[l for l in open('../c60_39.txt') if l.startswith('k <=')][0]; k,L=eval(s[s.index('(39'):]); H=nx.Graph([a for c in L for a in c]); f=next(nx.isomorphism.GraphMatcher(H,G).isomorphisms_iter()); own={}
for c in L:
    z=set.intersection(*map(set,c)).pop()
    for e in c: own[frozenset(f[x] for x in e)]=f[z]
print('temoin negatif, etiquetage a 39 types refute ?',refute(set(),own))
I=[v for v in G if v not in own.values()]; J=sum(1<<v for v in I)
with open('/tmp/ens39.txt','w') as h:
    for a,b in G.edges(): h.write(f'E {a} {b}\n')
    h.write(f'I {len(I)} {J}\n')
# (3)
par=[]
for y in itertools.product(range(5),repeat=5):
    for a in range(9):
        for b in range(9):
            y3,y6,y8,y15,y17=y
            if any(y) and 142*y3+158*y6+140*y8+140*y15+124*y17+68*a+60*b<=480 and (y3-y6)%2==0 and (2*y3+y6+y15+2*y17)%3==0 and (9*y3+y6+2*y8+2*a)%8==0 and (b+y15+y17)%2==0 and (2*a+b+y15+y17)%4==0 and (y6+y8+b+2*y15)%3==0 and (2*y8+a+b)%3==0: par.append((y,a,b))
print('section 4, cas pair non nul, solutions :',par)
