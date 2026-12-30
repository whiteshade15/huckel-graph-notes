#!/usr/bin/env python3
"""Controle independant (Floyd-Warshall, Python pur, aucune bibliotheque).
usage : python3 verifie.py fichier...   ; chaque fichier : 'W u-v u-v ...' sur une ligne.
Verifie : graphe simple, cubique, connexe, W annonce = somme des distances ; donne maille, diametre,
borne de Moore W*(3,n) = n(4n-37)/2 (valable pour 22 < n <= 46)."""
import sys
for f in sys.argv[1:]:
    t=open(f).read().split(); Wd=int(t[0]); E=[tuple(map(int,e.split('-'))) for e in t[1:]]
    n=max(max(e) for e in E)+1; INF=10**6
    assert all(u!=v for u,v in E) and len(set(frozenset(e) for e in E))==len(E)==3*n//2
    d=[[0 if i==j else INF for j in range(n)] for i in range(n)]
    for u,v in E: d[u][v]=d[v][u]=1
    assert all(sum(1 for j in range(n) if d[i][j]==1)==3 for i in range(n))
    # maille : pour chaque arete, plus court chemin sans cette arete (BFS)
    adj=[[j for j in range(n) if d[i][j]==1] for i in range(n)]
    g=INF
    for u,v in E:
        dist={u:0}; fr=[u]
        while fr and v not in dist:
            nx=[]
            for a in fr:
                for b in adj[a]:
                    if (a,b)!=(u,v) and b not in dist: dist[b]=dist[a]+1; nx.append(b)
            fr=nx
        if v in dist: g=min(g,dist[v]+1)
    for k in range(n):
        dk=d[k]
        for i in range(n):
            dik=d[i][k]; di=d[i]
            for j in range(n):
                if dik+dk[j]<di[j]: di[j]=dik+dk[j]
    assert max(max(r) for r in d)<INF, "non connexe"
    W=sum(d[i][j] for i in range(n) for j in range(i+1,n))
    hist={}
    for i in range(n):
        for j in range(i+1,n): hist[d[i][j]]=hist.get(d[i][j],0)+1
    print(f"{f}: n={n} cubique connexe W={W} annonce={Wd} {'OK' if W==Wd else 'ERREUR'} maille={g} diametre={max(hist)} distances={sorted(hist.items())} W*={n*(4*n-37)//2}")
    assert W==Wd
