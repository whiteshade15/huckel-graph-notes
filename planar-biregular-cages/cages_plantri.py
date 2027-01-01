# np({5,m};3) : plus petit graphe planaire dont les degrés sont 5 ou m (les deux présents).
# Tout graphe planaire simple est un sous-graphe couvrant d'une triangulation ; les degrés ne font que monter,
# donc G = T - (s arêtes) avec T triangulation de degré minimum >= 5 (plantri -m5 n, toutes, à isomorphisme près).
# Pour chaque T et chaque ensemble K de sommets de degré >= m destinés à avoir le degré m, on cherche s arêtes de T
# dont le vecteur de degrés vaut exactement l'excès d_T - cible.
import sys, subprocess, itertools
from math import comb
PLANTRI=sys.argv[1]; m=int(sys.argv[2]); n=int(sys.argv[3])
def graphs():
    p=subprocess.Popen([PLANTRI,'-m5',str(n)],stdout=subprocess.PIPE,stderr=subprocess.DEVNULL)
    data=p.stdout.read(); assert data[:15]==b'>>planar_code<<'
    i=15
    while i<len(data):
        nv=data[i]; i+=1; adj=[]
        for v in range(nv):
            l=[]
            while data[i]!=0: l.append(data[i]-1); i+=1
            i+=1; adj.append(l)
        yield adj
def find_edges(adj,x,s):
    # s arêtes de T entre sommets d'excès > 0, chaque sommet v utilisé exactement x[v] fois
    sup=[v for v in range(len(x)) if x[v]>0]
    E=[(u,v) for u in sup for v in adj[u] if v>u and x[v]>0]
    def rec(start,x,s,chosen):
        if s==0: return list(chosen) if all(c==0 for c in x) else None
        # premier sommet encore en excès
        u=next(v for v in range(len(x)) if x[v]>0)
        for (a,b) in E:
            if a==u or b==u:
                if x[a]>0 and x[b]>0 and (a,b) not in chosen:
                    x[a]-=1; x[b]-=1; chosen.add((a,b))
                    r=rec(0,x,s-1,chosen)
                    x[a]+=1; x[b]+=1; chosen.discard((a,b))
                    if r: return r
        return None
    return rec(0,list(x),s,set())
def connected(nv,edges):
    g={v:set() for v in range(nv)}
    for a,b in edges: g[a].add(b); g[b].add(a)
    seen={0}; st=[0]
    while st:
        u=st.pop()
        for w in g[u]:
            if w not in seen: seen.add(w); st.append(w)
    return len(seen)==nv
count=0; found=[]
for adj in graphs():
    count+=1; d=[len(l) for l in adj]
    for k in range(1,n+1):
        if (5*(n-k)+k*m)%2: continue
        e=(5*(n-k)+k*m)//2; s=3*n-6-e
        if s<0: break
        big=[v for v in range(n) if d[v]>=m]
        for K in itertools.combinations(big,k):
            x=[d[v]-(m if v in K else 5) for v in range(n)]
            if min(x)<0 or sum(x)!=2*s: continue
            r=find_edges(adj,x,s)
            if r is not None:
                Tedges=[(u,v) for u in range(n) for v in adj[u] if u<v]
                Ged=[ed for ed in Tedges if ed not in set(r)]
                found.append((k,K,r,connected(n,Ged),adj))
                break
        if found and found[-1][4] is adj: break
print('m',m,'n',n,'triangulations',count,'graphes trouves',len(found))
if found:
    k,K,r,c,adj=found[0]
    print('exemple: k=%d sommets de degre m'%k,K,'aretes retirees',r,'connexe',c)
    print('T adj', adj)
