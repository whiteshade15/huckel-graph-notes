# Outils independants : triangulations (listes cycliques de voisins, sens positif), isomorphismes, bascule, structure (T', regions, orbites).
import sys, json
def rot_from_triangles(tr):
    """tr : triangles non orientes d'une sphere simple -> listes cycliques coherentes"""
    by={}
    for i,t in enumerate(tr):
        for a in range(3): by.setdefault(frozenset((t[a],t[a-1])),[]).append(i)
    assert all(len(x)==2 for x in by.values())
    ori={0:tuple(tr[0])}; st=[0]
    while st:
        i=st.pop(); t=ori[i]
        for a in range(3):
            u,v=t[a],t[(a+1)%3]
            for j in by[frozenset((u,v))]:
                if j==i: continue
                w=next(x for x in tr[j] if x!=u and x!=v)
                if j in ori:
                    q=ori[j]; assert q[(q.index(v)+1)%3]==u
                else: ori[j]=(v,u,w); st.append(j)
    assert len(ori)==len(tr)
    nx={}
    for t in ori.values():
        for a in range(3): nx.setdefault(t[a],{})[t[(a+1)%3]]=t[(a+2)%3]
    R={}
    for v,d in nx.items():
        s=min(d); c=[s]
        while d[c[-1]]!=s: c.append(d[c[-1]])
        assert len(c)==len(d); R[v]=c
    assert len(R)-len(by)+len(tr)==2
    return [R[v] for v in range(len(R))]
def triangles(R):
    return {frozenset((v,r[i],r[i-1])) for v,r in enumerate(R) for i in range(len(r))}
def from_graph(N,faces):
    """dual d'une cage : faces = listes d'atomes ; verifie que ce sont les faces du graphe N"""
    at={}
    for f,c in enumerate(faces):
        for i,a in enumerate(c):
            assert c[i-1] in N[a]; at.setdefault(a,[]).append(f)
    assert all(len(x)==3 for x in at.values()) and len(at)==len(N)
    return rot_from_triangles([at[a] for a in range(len(N))])
def isos(X,Y):
    """tous les isomorphismes de cartes X->Y : (sens, application)"""
    if sorted(map(len,X))!=sorted(map(len,Y)): return
    from collections import Counter
    cnt=Counter(map(len,X)); d=min(cnt,key=lambda k:cnt[k]); u=next(i for i,r in enumerate(X) if len(r)==d)
    for v,r in enumerate(Y):
        if len(r)!=d: continue
        for j in range(d):
            for s in (1,-1):
                m={u:v}; pos={u:j}; st=[u]; ok=True
                while st and ok:
                    x=st.pop(); a=X[x]; b=Y[m[x]]; k=pos[x]
                    if len(a)!=len(b): ok=False; break
                    for t,p in enumerate(a):
                        q=b[(k+s*t)%len(b)]
                        if p in m:
                            if m[p]!=q: ok=False; break
                        else:
                            m[p]=q; pq=Y[q]; i=X[p].index(x); pos[p]=(pq.index(m[x])-s*i)%len(pq); st.append(p)
                if ok and len(set(m.values()))==len(X): yield s,m
def bascule(R,A,B):
    """remplace AB par CD ; None si CD existe deja"""
    i=R[A].index(B); C=R[A][(i+1)%len(R[A])]; D=R[A][i-1]
    if D in R[C]: return None
    S=[list(r) for r in R]; S[A].remove(B); S[B].remove(A)
    for x,y in ((C,D),(D,C)):
        r=S[x]; ia,ib=r.index(A),r.index(B); n=len(r)
        r.insert(max(ia,ib) if abs(ia-ib)==1 else n, y)
    return S,C,D
def ordre(m):
    p=dict(m);o=1
    while any(a!=b for a,b in p.items()): p={a:m[b] for a,b in p.items()}; o+=1
    return o
def basculables(R):
    for A,r in enumerate(R):
        for i,B in enumerate(r):
            if A<B and len(r)==6==len(R[B]) and len(r)==6 and len(R[r[(i+1)%6]])==5==len(R[r[i-1]]): yield A,B
def structure(R,A,B,s,m,C,D):
    """suite g_k, regions (union de triangles), cordes par region, bords par region, V_i disjointes"""
    f=lambda e:frozenset(m[x] for x in e)
    g=[frozenset((C,D))]; E={frozenset((v,w)) for v,r in enumerate(R) for w in r}
    while g[-1]!=frozenset((A,B)):
        g.append(f(g[-1])); assert g[-1] in E and len(g)<=len(E)+1
    ch=set(g[1:]); assert len(ch)==len(g)-1
    # composantes de T'
    comp={}
    def cc(adj):
        out={}
        for v in adj:
            if v in out: continue
            out[v]=v; st=[v]
            while st:
                x=st.pop()
                for y in adj[x]:
                    if y not in out: out[y]=v; st.append(y)
        return out
    comp=cc({v:[w for w in r if frozenset((v,w)) not in ch] for v,r in enumerate(R)})
    T=triangles(R); by={}
    for t in T:
        for x in t: by.setdefault(t-{x},[]).append(t)
    reg=cc({t:[u for x in t if t-{x} in ch for u in by[t-{x}] if u!=t] for t in T})
    cr=[reg[by[e][0]] for e in g[1:]]
    r=len(set(cr)); c=len(ch)//r
    assert all(cr[i]==cr[i%r] for i in range(len(cr))) and len(set(cr[:r]))==r   # un seul cycle de regions
    bords=[]
    for q in set(cr): bords.append(len({comp[x] for t in T if reg[t]==q for x in t}))
    V=[frozenset(by[e]) for e in g[1:]]; disj=len(set().union(*V))==2*len(V)
    deg1=[]
    return dict(M=len(ch),r=r,c=c,connexe=len(set(comp.values()))==1,b=sorted(set(bords)),disjointes=disj,ordre=ordre(m),sens=s)
def analyse(R):
    aut=sum(1 for _ in isos(R,R)); out=[]
    for A,B in basculables(R):
        x=bascule(R,A,B)
        if not x: continue
        S,C,D=x
        for s,m in isos(S,R): out.append(((A,B),structure(R,A,B,s,m,C,D)))
    return aut,out
def isole(R): return all(len(R[w])==6 for r in R if len(r)==5 for w in r)
def lire(p):
    d=json.load(open(p))
    if 'faces' not in d:   # cage IPR sans liste de faces : les faces sont les cycles de longueur 5 et 6 (Euler et orientation reverifies ensuite)
        N=d['voisins']; F=set()
        def ext(c):
            for w in N[c[-1]]:
                if w==c[0] and len(c) in (5,6): F.add(frozenset(c)) or cyc.setdefault(frozenset(c),list(c))
                elif w>c[0] and w not in c and len(c)<6: ext(c+[w])
        cyc={}
        for a in range(len(N)): ext([a])
        d['faces']=list(cyc.values())
    return from_graph(d['voisins'],d[[k for k in d if k!='voisins'][0]])
