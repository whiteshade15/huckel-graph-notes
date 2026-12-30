"""Relecture independante (n'importe pas verif.py). Usage : python3 controle.py ../scripts/donnees
Reseau represente par un gros dictionnaire de sites (classe, x,y,z) ; cycles de 5 par recollement de chemins de longueur 2 et 3 ;
maximum d'amas par ensemble independant pondere (branchement + decoupage en composantes) ; suites de coordination contre OEIS."""
import json,sys,glob,os,functools
from fractions import Fraction
from collections import Counter,deque
sys.setrecursionlimit(10000)
here=os.path.dirname(os.path.abspath(__file__))
OE=json.load(open(here+'/oeis.json')); NOM={'ITQ-1':'MWW','ITQ-3':'ITE','ITQ-7':'ISV','ITQ-12':'ITW'}
def voisins(N,v): return [(j,v[1]+a,v[2]+b,v[3]+c) for j,(a,b,c) in N[v[0]]]
def shift(v,t,s=1): return (v[0],v[1]+s*t[0],v[2]+s*t[1],v[3]+s*t[2])
def cycles5(N):
    """cycles de 5 a translation pres : ensembles canoniques"""
    out=set()
    for i in range(len(N)):
        o=(i,0,0,0); V1=voisins(N,o)
        P2={}                                  # extremite -> milieux, chemins de longueur 2 partant de o
        for m in V1:
            for e in voisins(N,m):
                if e!=o: P2.setdefault(e,set()).add(m)
        for e in P2:                           # deux chemins de longueur 2 dont les bouts sont voisins
            for f in voisins(N,e):
                if f in P2:
                    for m in P2[e]:
                        for q in P2[f]:
                            S={o,m,e,f,q}
                            if len(S)==5:
                                L=[tuple(sorted(shift(v,u[1:],-1) for v in S)) for u in S]; out.add(min(L))
    return out
def suite(N,i,k):
    seen={(i,0,0,0)}; F=list(seen); r=[1]
    for _ in range(k):
        G=set()
        for v in F: G.update(voisins(N,v))
        F=G-seen; seen|=F; r.append(len(F))
    return r
def mis(w,adj):
    """max pondere exact, recursion sur composantes, sommet de degre max"""
    @functools.lru_cache(None)
    def f(S):
        if not S: return 0
        s=next(iter(S)); comp={s}; q=[s]
        while q:
            for y in adj[q.pop()]:
                if y in S and y not in comp: comp.add(y); q.append(y)
        if len(comp)<len(S): return f(frozenset(comp))+f(S-comp)
        if len(S)==1: return w[s]
        v=max(S,key=lambda x:(len(adj[x]&S),x))
        return max(f(S-{v}),w[v]+f(S-{v}-adj[v]))
    return f(frozenset(x for x in range(len(w)) if w[x]))
def controle(d):
    n=d['n']; N=[[(j,tuple(t)) for j,t in x] for x in d['voisins']]
    assert len(N)==n
    for i in range(n):
        assert len(set(N[i]))==4
        for v in voisins(N,(i,0,0,0)): assert v!=(i,0,0,0) and (i,0,0,0) in voisins(N,v)
    # reseau connexe et 3-periodique : le site 0 atteint tous les translates de base et toutes les classes
    b=2; seen={(0,0,0,0)}; Q=deque(seen)
    while Q:
        for v in voisins(N,Q.popleft()):
            if v not in seen and max(map(abs,v[1:]))<=b: seen.add(v); Q.append(v)
    assert all((i,)+t in seen for i in range(n) for t in ((0,0,0),(1,0,0),(0,1,0),(0,0,1)))
    # symetries
    cl=[{i} for i in range(n)]
    for g in d['symetries']:
        M=g['matrice']; im=g['image']
        def app(v): j,t=im[v[0]]; return (j,)+tuple(t[c]+sum(v[1+k]*M[k][c] for k in range(3)) for c in range(3))
        D=(M[0][0]*(M[1][1]*M[2][2]-M[1][2]*M[2][1])-M[0][1]*(M[1][0]*M[2][2]-M[1][2]*M[2][0])+M[0][2]*(M[1][0]*M[2][1]-M[1][1]*M[2][0]))
        assert D in (1,-1) and sorted(x[0] for x in im)==list(range(n))
        for i in range(n):
            o=(i,0,0,0); assert sorted(map(app,voisins(N,o)))==sorted(voisins(N,app(o)))
            a,c=[next(k for k in cl if z in k) for z in (i,im[i][0])]
            if a is not c: cl.remove(c); a|=c
    C5=cycles5(N); 
    corde=0
    for c in C5:
        if sum(1 for u in c for v in voisins(N,u) if v in c)!=10: corde+=1
    # conflits
    conf=[set(voisins(N,(i,0,0,0))) for i in range(n)]; dans5=set()
    for c in C5:
        for u in c:
            for v in c:
                if u!=v:
                    r=shift(v,u[1:],-1)
                    if r in conf[u[0]] and r in voisins(N,(u[0],0,0,0)): dans5.add((u[0],r))
                    if d['regle']=='T': conf[u[0]].add(r)
    # amas
    A=[(i,)+tuple(t) for i,t in d['amas']]; w=d['poids']; assert len(set(A))==len(A)==len(w) and min(w)>=0
    for c in cl: assert sum(x for x,v in zip(w,A) if v[0] in c)==d['D']*len(c)
    adj=[{b for b in range(len(A)) if shift(A[b],A[a][1:],-1) in conf[A[a][0]]} for a in range(len(A))]
    M=Fraction(mis(w,adj),d['D']); assert M==Fraction(*d['valeur']),(M,d['valeur'])
    # arrangement
    H=d['periode']; al={(i,)+tuple(t) for i,t in d['aluminium']}; assert len(al)==len(d['aluminium'])
    for v in al:
        assert 0<=v[0]<n and all(0<=x<h for x,h in zip(v[1:],H))
        for r in conf[v[0]]:
            u=shift(r,v[1:]); assert (u[0],)+tuple(x%h for x,h in zip(u[1:],H)) not in al
    assert Fraction(len(al),H[0]*H[1]*H[2])==M
    # OEIS
    K=12; S=[tuple(suite(N,i,K)) for i in range(n)]; code=NOM.get(d['reseau'],d['reseau'])
    ref=Counter(tuple(int(x) for x in k.split(',')[:K+1]) for k,v in OE[code].items() for _ in v)
    oe='sans OEIS' if not ref else ('OEIS=oui' if set(ref)==set(S) else 'OEIS=NON')
    return n,sorted(map(len,cl)),len(C5),corde,M,4*n-len(dans5),oe,len(set(S)),sum(ref.values()),C5,cl,conf,A,w
if __name__=='__main__':
    for f in sorted(glob.glob(sys.argv[1]+'/*.json')):
        d=json.load(open(f)); r=controle(d)
        print(f"{d['reseau']:7s}{d['regle']} n={r[0]:3d} orbites={r[1]} anneaux5={r[2]} avec corde={r[3]} M={r[4]} Si/Al={float((r[0]-r[4])/r[4]):.3f} liaisons hors anneaux5={r[5]//2} {r[6]} (suites distinctes {r[7]}, OEIS {r[8]}) OK",flush=True)
