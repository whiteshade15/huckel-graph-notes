import json,sys
from recherche import *
for nm,(P,e,N,ax) in {'128A':((2,9,15,20),(6,20),22,'v'),'128B':((2,10,14,20),(21,64),22,'v'),'198A':((6,16,24,26),(29,52),33,'h'),'198B':((10,13,19,30),(14,43),33,'h')}.items():
    d=[6]*N
    for p in P:d[p]=5
    K=embed(wind(d,ax,ax)); fl=[f for f in flips(K) if f[:2]==e][0]; F=flip(K,*fl)
    # dual -> graphe cubique
    tri={}
    for v,r in enumerate(F):
        for i,w in enumerate(r): tri.setdefault(frozenset((v,w,r[(i+1)%len(r)])),len(tri))
    adj=[[] for _ in tri]
    for v,r in enumerate(F):
        L=len(r)
        for i in range(L):
            a=tri[frozenset((v,r[i],r[(i+1)%L]))]; b=tri[frozenset((v,r[(i+1)%L],r[(i+2)%L]))]
            if b not in adj[a]: adj[a].append(b)
            if a not in adj[b]: adj[b].append(a)
    faces=[[tri[frozenset((v,r[i],r[(i+1)%len(r)]))] for i in range(len(r))] for v,r in enumerate(F)]
    json.dump({'voisins':[sorted(a) for a in adj],'faces':faces},open(f'cage{nm}.json','w'))
    print(nm,len(adj),len(faces),test(F))
