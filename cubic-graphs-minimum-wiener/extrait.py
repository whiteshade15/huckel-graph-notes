# Extrait des journaux le meilleur graphe par ordre et compte les classes d'isomorphisme (networkx).
import networkx as nx, glob, re
for n,best in ((40,2474),(42,2783),(44,3102),(46,3453)):
    gs=[]
    for f in glob.glob(f'journaux/*_{n}.log'):
        for line in open(f):
            t=line.split()
            if int(t[2])==best: gs.append(nx.Graph([tuple(map(int,e.split('-'))) for e in t[3:]]))
    cls=[]
    for G in gs:
        if not any(nx.is_isomorphic(G,H) for H in cls): cls.append(G)
    print(n,best,'graphes trouves',len(gs),'classes',len(cls),'girths',[nx.girth(G) for G in cls])
    for i,G in enumerate(cls):
        open(f'graphes/cubique{n}_W{best}_{i+1}.txt','w').write(str(best)+' '+' '.join(f'{min(e)}-{max(e)}' for e in sorted(tuple(sorted(e)) for e in G.edges))+'\n')
