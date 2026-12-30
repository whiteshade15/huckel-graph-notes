#!/usr/bin/env python3
"""Existe-t-il un graphe cubique a n sommets, de maille >= 7, avec au plus k paires a distance >= 5 ?
usage : python3 sat_far.py n k [limite_s]     (22 < n <= 46, k < n/2)
Forme normale : le sommet 0 n'est dans aucune paire lointaine (possible car 2k < n) ; son arbre de
parcours en largeur de rayon 3 est fixe sur 0..21 ; les n-22 autres sommets sont a distance 4 de 0.
Sortie : SAT + aretes (verifiees ici par un calcul direct), ou UNSAT."""
import sys, itertools, time
from pysat.solvers import Cadical153
from pysat.card import CardEnc, EncType
n=int(sys.argv[1]); k=int(sys.argv[2])
assert 22<n<=46 and 2*k<n
V=range(n); cnt=[0]; cl=[]
def new(): cnt[0]+=1; return cnt[0]
x={}
for u in V:
    for v in range(u+1,n): x[u,v]=x[v,u]=new()
tree=[(0,1),(0,2),(0,3)]+[(i,2*i+2) for i in range(1,10)]+[(i,2*i+3) for i in range(1,10)]
tset=set(tree)|{(b,a) for a,b in tree}
leaves=range(10,22); L4=range(22,n)
def branch(l):
    while l>3: l=(l-2)//2
    return l
for u in V:
    for v in range(u+1,n):
        if (u,v) in tset: cl.append([x[u,v]])
        elif u<10 or v<10: cl.append([-x[u,v]])            # sommets internes : degre deja 3 (ou feuille-parent)
        elif v<22 and branch(u)==branch(v): cl.append([-x[u,v]])
# degres
top=cnt[0]
for u in V:
    lits=[x[u,v] for v in V if v!=u]
    c=CardEnc.equals(lits=lits,bound=3,top_id=cnt[0],encoding=EncType.seqcounter); cnt[0]=max(cnt[0],c.nv); cl+=c.clauses
# p(u,v) : chemin de longueur 2 ; q(u,w,v)
p={}; 
for u in V:
    for v in range(u+1,n):
        p[u,v]=p[v,u]=new(); qs=[]
        for w in V:
            if w in (u,v): continue
            q=new(); qs.append(q); cl.append([-q,x[u,w]]); cl.append([-q,x[w,v]]); cl.append([q,-x[u,w],-x[w,v]])
        cl.append([-p[u,v]]+qs)
        for q in qs: cl.append([-q,p[u,v]])
        for a,b in itertools.combinations(qs,2): cl.append([-a,-b])     # pas de 4-cycle
        cl.append([-x[u,v],-p[u,v]])                                    # pas de triangle
# 5-cycles
for u in V:
    for b in V:
        if b==u: continue
        for c in range(b+1,n):
            if c==u: continue
            cl.append([-p[u,b],-p[u,c],-x[b,c]])
# 6-cycles
for u in V:
    for c in range(u+1,n):
        for b1 in V:
            if b1 in (u,c): continue
            for b2 in range(b1+1,n):
                if b2 in (u,c): continue
                cl.append([x[u,c],-x[c,b1],-x[c,b2],-p[u,b1],-p[u,b2]])
# proche(u,v) => distance <= 4 (rencontre au milieu)
def le2(u,w): return None if u==w else (x[u,w],p[u,w])
far=[]
for u in V:
    for v in range(u+1,n):
        nr=new(); ms=[]
        for w in V:
            m=new(); ms.append(m)
            for a in (le2(u,w),le2(w,v)):
                if a is not None: cl.append([-m,a[0],a[1]])
        cl.append([-nr]+ms); far.append(-nr)
        if u==0: cl.append([nr])
if k==0: cl+=[[-f] for f in far]
else:
    c=CardEnc.atmost(lits=far,bound=k,top_id=cnt[0],encoding=EncType.seqcounter); cnt[0]=max(cnt[0],c.nv); cl+=c.clauses
# chaque sommet de L4 a un voisin feuille ; rangees (vers les feuilles) en ordre lexicographique decroissant
for a in L4: cl.append([x[a,l] for l in leaves])
for a in list(L4)[:-1]:
    b=a+1; eq=None                                   # ligne(a) >= ligne(b)
    for l in leaves:
        xa,xb=x[a,l],x[b,l]
        if eq is None: cl.append([xa,-xb]); e=new(); cl.append([-e,xa,-xb]); cl.append([-e,-xa,xb]); cl.append([e,xa,xb]); cl.append([e,-xa,-xb]); eq=e
        else:
            cl.append([-eq,xa,-xb]); e=new(); cl.append([-e,eq]); cl.append([-e,xa,-xb]); cl.append([-e,-xa,xb]); cl.append([e,-eq,xa,xb]); cl.append([e,-eq,-xa,-xb]); eq=e
t=time.time(); s=Cadical153(bootstrap_with=cl)
r=s.solve()
print(f"n={n} k={k} vars={cnt[0]} clauses={len(cl)} temps={time.time()-t:.1f}s ->", "SAT" if r else "UNSAT", flush=True)
if r:
    mod=set(l for l in s.get_model() if l>0)
    E=[(u,v) for u in V for v in range(u+1,n) if x[u,v] in mod]
    adj={u:[] for u in V}
    for u,v in E: adj[u].append(v); adj[v].append(u)
    assert all(len(adj[u])==3 for u in V)
    W=0; farp=0; g=99
    for s0 in V:
        d={s0:0}; par={s0:-1}; fr=[s0]
        while fr:
            nx=[]
            for a in fr:
                for b in adj[a]:
                    if b not in d: d[b]=d[a]+1; par[b]=a; nx.append(b)
                    elif par[a]!=b: g=min(g,d[a]+d[b]+1)
            fr=nx
        assert len(d)==n; W+=sum(d.values()); farp+=sum(1 for v in d.values() if v>=5)
    print("verifie : W =",W//2,"maille =",g,"paires lointaines =",farp//2)
    print(W//2," ".join(f"{u}-{v}" for u,v in E))
