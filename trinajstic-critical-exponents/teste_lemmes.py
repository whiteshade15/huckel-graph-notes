# teste_lemmes.py : controle, sur beaucoup d'arbres, de chaque inegalite utilisee dans la preuve
# de la borne inferieure (note.md). Les eta sont calcules PAR LA DEFINITION (distances), sans
# les formules de la preuve.  Usage : python3 teste_lemmes.py [graine]   (sortie attendue : "0 echec")
import sys, random, math
from fractions import Fraction
from itertools import combinations
def dist_all(n,adj):
    D=[]
    for s in range(n):
        d=[-1]*n; d[s]=0; q=[s]
        for u in q:
            for w in adj[u]:
                if d[w]<0: d[w]=d[u]+1; q.append(w)
        D.append(d)
    return D
def check(n,edges,alpha,stats):
    adj=[[] for _ in range(n)]
    for u,v in edges: adj[u].append(v); adj[v].append(u)
    if max(len(a) for a in adj)==n-1: return  # etoile
    D=dist_all(n,adj); N=n-2
    def eta(u,v): return sum(1 for w in range(n) if D[u][w]<D[v][w])-sum(1 for w in range(n) if D[v][w]<D[u][w])
    phi=lambda x: (abs(x)/N)**alpha
    # centroide
    def comp_sizes(c):
        res=[]
        for w in adj[c]:
            res.append(sum(1 for x in range(n) if D[w][x]<D[c][x]))
        return res
    c=next(v for v in range(n) if max(comp_sizes(v))<=n/2)
    par=[-1]*n; order=[c]
    for u in order:
        for w in adj[u]:
            if w!=par[u]: par[w]=u; order.append(w)
    s=[1]*n
    for u in reversed(order):
        if u!=c: s[par[u]]+=s[u]
    ch=[[w for w in adj[u] if w!=par[u]] for u in range(n)]
    I=[v for v in range(n) if v!=c and ch[v]]
    assert I
    F=sum(phi(eta(u,v)) for u,v in combinations(range(n),2))
    # identite de depart
    nonadj=sum(phi(eta(u,v)) for u,v in combinations(range(n),2) if D[u][v]>=2)
    lhs=F-(n-1); rhs=nonadj-sum(1-phi(n-2*s[v]) for v in I)
    assert abs(lhs-rhs)<1e-9,"identite"
    for v in range(n):
        if v!=c: assert abs(eta(par[v],v))==n-2*s[v] and s[v]<=n/2
    light=[v for v in I if phi(n-2*s[v])>=0.5]; heavy=[v for v in I if phi(n-2*s[v])<0.5]
    hs=set(heavy); s0=1+N/(4*alpha)
    for v in heavy: assert s[v]>s0,"seuil lourd"
    for v in heavy: assert par[v]==c or par[v] in hs
    used=set()
    def use(a,b):
        k=(min(a,b),max(a,b)); assert k not in used,"paire reutilisee"; assert D[a][b]>=2; used.add(k)
    cover=0.0
    for v in light:
        tot=0
        for x in ch[v]:
            e=eta(par[v],x); assert e==n-s[v]-s[x]; assert phi(e)>=0.5; use(par[v],x); tot+=phi(e)
        assert tot>=1-phi(n-2*s[v])
    h=len(heavy); stats['arbres']+=1
    if h==0: assert lhs>0; stats['h0']+=1; return
    # cas A : gains sous un enfant lourd w de c
    usedA=set(used); GA=0.0
    w=next(v for v in ch[c] if v in hs)
    sub=[w]
    for u in sub: sub.extend(ch[u])
    cnt_nonheavy=0
    for x in sub:
        if x in hs: continue
        cnt_nonheavy+=1
        u=x
        while par[u] not in hs: u=par[u]
        top=u; hv=par[top]           # hv lourd, top enfant de hv sur le chemin
        if x==top:
            if not ch[x]:
                e=eta(par[hv],x); assert e==n-s[hv]-1 and phi(e)>=2.0**(-alpha)-1e-12
                k=(min(x,par[hv]),max(x,par[hv])); assert k not in usedA; usedA.add(k); GA+=phi(e)
        else:
            e=eta(par[hv],x); assert e>=n-2*s[top] and phi(e)>=0.5 and D[par[hv]][x]>=3
            k=(min(x,par[hv]),max(x,par[hv])); assert k not in usedA; usedA.add(k); GA+=phi(e)
    if alpha>=2: assert GA>=2.0**(-alpha)*cnt_nonheavy-1e-9 and cnt_nonheavy>s0-h-1e-9,"cas A"
    assert lhs>=GA-h-1e-9
    # cas B : segments
    hch={v:[x for x in ch[v] if x in hs] for v in heavy}
    minimal=[v for v in heavy if not hch[v]]; r=len(minimal)
    assert r<4*alpha,"r<4alpha"
    bottoms=[v for v in heavy if len(hch[v])!=1]
    assert len(bottoms)<=2*r-1
    GB=0.0; tot_vertices=0
    for b in bottoms:
        seg=[b]
        while True:
            p=par[seg[-1]]
            if p in hs and len(hch[p])==1: seg.append(p)
            else: break
        seg.reverse(); t=len(seg); tot_vertices+=t
        below=[]; st=list(ch[b])
        for u in st: below.append(u); st.extend(ch[u])
        assert len(below)==s[b]-1 and s[b]-1>N/(4*alpha)
        g=0.0
        for j in range(1,t):
            for x in below:
                e=eta(seg[j-1],x); assert e>=t+j-1,"eta segment"; use(seg[j-1],x); g+=phi(e)
        if t>=2: assert g>(t-1)*(N/(4*alpha))*(t/N)**alpha-1e-9
        GB+=g
    assert tot_vertices==h
    assert lhs>=GB-h-1e-9,"cas B"
    stats['h>0']+=1
def rand_tree(n,rng,kind):
    if kind==0: return [(i,rng.randrange(i)) for i in range(1,n)]
    if kind==1: return [(i,rng.randrange(max(0,i-3),i)) for i in range(1,n)]       # allonge
    if kind==2:                                                                    # double balai
        k=rng.randrange(2,n-2); a=rng.randrange(1,n-k); e=[(i,i-1) for i in range(1,k)]
        for i in range(k,n): e.append((i,0 if i-k<a else k-1))
        return e
    if kind==3:                                                                    # chenille / araignee
        k=rng.randrange(2,n); e=[(i,i-1) for i in range(1,k)]
        for i in range(k,n): e.append((i,rng.randrange(k)))
        return e
    e=[]; legs=rng.randrange(2,6); last=[0]*legs                                   # araignee a balais
    for i in range(1,n):
        L=rng.randrange(legs)
        if rng.random()<0.3: e.append((i,last[L])); last[L]=i
        else: e.append((i,last[L]))
    return e
if __name__=="__main__":
    seed=int(sys.argv[1]) if len(sys.argv)>1 else 20261228
    rng=random.Random(seed); stats={'arbres':0,'h0':0,'h>0':0}; fails=0
    for it in range(6000):
        n=rng.randrange(5,61); kind=rng.randrange(5)
        alpha=rng.choice([1,1.5,2,2.5,3,4,6,10,20])
        try: check(n,rand_tree(n,rng,kind),alpha,stats)
        except AssertionError as ex:
            fails+=1; print("ECHEC",n,kind,alpha,ex)
            if fails>10: break
    print("graine",seed,stats,fails,"echec")
