#!/usr/bin/env python3
"""Verifie, sans dependance et sans utiliser le plongement, qu'une cage contredit la conjecture 1 d'arXiv 2609.02585.
Tous les isomorphismes entre F-S et F-S' (|S|=|S'|=2) sont enumeres par retour en arriere sur le graphe abstrait."""
import json,sys,itertools
from collections import defaultdict
def need(c,msg):
    if not c: print('ECHEC',msg); sys.exit(1)
def colors(V,adj):
    c={v:sum(w in V for w in adj[v]) for v in V}
    for _ in range(12):
        c={v:hash((c[v],tuple(sorted(c[w] for w in adj[v] if w in V)))) for v in V}   # tuples d'entiers : hash deterministe
    return c
def isos(V,W,adj,cv,cw):
    """tous les isomorphismes F[V]->F[W] ; F[V] suppose connexe (controle)"""
    byc=defaultdict(list)
    for w in W: byc[cw[w]].append(w)
    cnt=defaultdict(int)
    for v in V: cnt[cv[v]]+=1
    if any(cnt[k]!=len(byc[k]) for k in cnt): return
    r=min(V,key=lambda v:(cnt[cv[v]],v)); order=[r]; par={r:None}
    for x in order:
        for y in adj[x]:
            if y in V and y not in par: par[y]=x; order.append(y)
    need(len(order)==len(V),'connexite')
    pos={v:i for i,v in enumerate(order)}
    back=[[y for y in adj[v] if y in V and pos[y]<pos[v]] for v in order]
    m={};used=set()
    sys.setrecursionlimit(10000)
    def rec(i):
        if i==len(order): yield dict(m); return
        v=order[i]; cand=byc[cv[v]] if par[v] is None else [w for w in adj[m[par[v]]] if w in W]
        for w in cand:
            if w in used or cw[w]!=cv[v] or any(m[y] not in adj[w] for y in back[i]): continue
            m[v]=w;used.add(w); yield from rec(i+1); used.discard(w); del m[v]
    yield from rec(0)
def main(f):
    J=json.load(open(f)); adj=[set(a) for a in J['voisins']]; faces=J['faces']; n=len(adj); all_=frozenset(range(n))
    need(all(len(a)==3 and i not in a and all(i in adj[j] for j in a) for i,a in enumerate(adj)),'cubique')
    ec=defaultdict(int); vf=defaultdict(list)
    for k,F in enumerate(faces):
        need(len(set(F))==len(F),'face')
        for a,b in zip(F,F[1:]+F[:1]): need(b in adj[a],'arete'); ec[frozenset((a,b))]+=1
        for a in F: vf[a].append(k)
    need(len(ec)==3*n//2 and set(ec.values())=={2} and all(len(x)==3 for x in vf.values()) and n-3*n//2+len(faces)==2,'sphere')
    sz=[len(F) for F in faces]; need(sorted(set(sz))==[5,6] and sz.count(5)==12,'12 pentagones')
    need(all(sum(sz[k]==5 for k in x)<=1 for x in vf.values()),'pentagones isoles')
    # 3-connexe
    def conn(V):
        s=[next(iter(V))];z=set(s)
        while s:
            for y in adj[s.pop()]:
                if y in V and y not in z: z.add(y);s.append(y)
        return len(z)==len(V)
    need(conn(all_) and all(conn(all_-set(S)) for k in(1,2) for S in itertools.combinations(range(n),k)),'3-connexe')
    print(f,': fullerene a',n,'atomes, pentagones isoles, 3-connexe')
    c=colors(all_,adj); A=list(isos(all_,all_,adj,c,c)); need(len(A)==1,'asymetrique'); print('  asymetrique : seul automorphisme = identite')
    def groups(k):
        G=defaultdict(list)
        for S in itertools.combinations(range(n),k):
            V=all_-set(S); cc=colors(V,adj); G[hash(tuple(sorted(cc.values())))].append((S,V,cc))
        return G
    for k in(1,2):
        res=[]
        for L in groups(k).values():
            for S,V,cv in L:
                for S2,W,cw in L:
                    for m in isos(V,W,adj,cv,cw):
                        if any(a!=b for a,b in m.items()): res.append((S,S2,m))
        print('  deficience',k,':',len(res),'automorphismes partiels non triviaux')
    # presque-miroir ? auto-inverse au sens de la definition 3
    need(len(res)>0,'profondeur 2')
    # orientation : faces orientees de facon coherente
    fo=[list(faces[0])]; 
    nxt={}
    F0=[list(F) for F in faces]; e2f=defaultdict(list)
    for k,F in enumerate(F0):
        for a,b in zip(F,F[1:]+F[:1]): e2f[frozenset((a,b))].append(k)
    done={0};st=[0]
    while st:
        k=st.pop();F=F0[k]
        for a,b in zip(F,F[1:]+F[:1]):
            j=[x for x in e2f[frozenset((a,b))] if x!=k][0]; H=F0[j]; same=(a,b) in list(zip(H,H[1:]+H[:1]))
            if j in done: need(not same,'orientation')
            else:
                if same: H.reverse()
                done.add(j);st.append(j)
    for F in F0:
        for a,b,d in zip(F,F[1:]+F[:1],F[2:]+F[:2]): nxt[(b,a)]=d      # suivant cyclique autour de b
    good=0
    for S,S2,m in res:
        selfinv=all(m[m[x]]==x for x in m if m[x] in m)
        inter=[x for x in m if adj[x]<=set(m)]
        rev=sum(all(nxt[(m[x],m[nxt[(x,a)]])]==m[a] for a in adj[x]) for x in inter)
        bad=sum(1 for x in m if m[x] in m and m[m[x]]!=x)
        print('   ',S,'->',S2,'| auto-inverse',selfinv,'| atomes ou phi(phi(x))!=x :',bad,'| interieurs renverses',rev,'/',len(inter),'| fixes',sum(m[x]==x for x in m))
        good+=selfinv and rev==len(inter)
    print('  presque-miroirs de deficience 2 :',good); need(good==0,'conjecture non contredite'); print('  CONTRE-EXEMPLE CONFIRME')
for f in sys.argv[1:]: main(f)
