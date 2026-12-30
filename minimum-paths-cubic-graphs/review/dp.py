# Relecture : programme dynamique exact sur les arbres de ponts, independant de la section 4.
# Branche = (taille impaire, R, T). pn est croissante en R et T de chaque branche -> fronts de Pareto (egaux conserves avec structures).
# Morceaux a k>=2 ports : petits (cyclomatique q<=QX) enumeres exactement, avec bornes symetriques (rho=min R, tau=min p(u,v), T exact)
#  minimisees sur les placements non domines ; q plus grand : lemme A. Bouts : fronts exacts m<=15 (multigen.out), au-dela lemmes A et C.
# => la DP est une borne INFERIEURE rigoureuse (modulo lemmes A, C) ; comparee a la formule.
import sys, re, itertools
from math import comb
from functools import lru_cache
NMAX=int(sys.argv[1]); QX=4
# ---------- petits morceaux
def cubic_multi(N):
    # tous les multigraphes cubiques 2-connexes a N=2,4,6 sommets par insertion (sans dedoublonnage fin)
    if N==2:return {((0,1),(0,1),(0,1))}
    out=set()
    for E in cubic_multi(N-2):
        E=list(E);x,y=N-2,N-1
        for i in range(len(E)):
            for j in range(i,len(E)):
                a,b=E[i]
                if i==j: F=E[:i]+E[i+1:]+[(a,x),(x,y),(x,y),(b,y)]
                else:
                    c,d=E[j];F=[e for t,e in enumerate(E) if t not in(i,j)]+[(a,x),(b,x),(c,y),(d,y),(x,y)]
                F=[tuple(sorted(e)) for e in F]
                out.add(min(tuple(sorted(tuple(sorted((p[u],p[v]))) for u,v in F)) for p in itertools.permutations(range(N))))
    return out
def paths(n,adj,u):
    c=[0]*n;seen=[False]*n
    def go(x):
        c[x]+=1;seen[x]=True
        for y in adj[x]:
            if not seen[y]:go(y)
        seen[x]=False
    go(u);return c
def pieces(k,q):
    """ensemble des matrices exactes (matrice p entre ports, R par port, T) des morceaux simples"""
    out={}
    if q==1:
        if k<3:return out
        out[(tuple(tuple(1 if i==j else 2 for j in range(k)) for i in range(k)),(2*k-1,)*k,k*k)]=1;return out
    N=2*q-2
    for E in cubic_multi(N):
        for dist in itertools.combinations_with_replacement(range(len(E)),k):
            n=N;adj=[[] for _ in range(N+k)];ok=True;seen=set()
            for i,(a,b) in enumerate(E):
                p=a
                for _ in range(dist.count(i)):
                    adj[p].append(n);adj[n].append(p);seen.add((p,n));p=n;n+=1
                e=(min(p,b),max(p,b))
                if e in seen: ok=False;break
                seen.add(e);adj[p].append(b);adj[b].append(p)
            if not ok:continue
            M=[paths(n,adj,u) for u in range(n)]
            T=(sum(map(sum,M))+n)//2;P=range(N,n)
            out[(tuple(tuple(M[u][v] for v in P) for u in P),tuple(sum(M[u]) for u in P),T)]=1
    return out
def sym(k,q):
    n=k-2+2*q
    low=(1+(q+1)*(n-1),q+1,n+(q+1)*comb(n,2))
    if q==1:return {(2*k-1,2,k*k)} if k>=3 else set()   # cycle a 2 ports : arete double, exclu
    if q<=QX and n<=11 and k<=(7 if q==2 else 5 if q==3 else 4):
        S=set()
        for M,R,T in pieces(k,q):
            tau=min(M[i][j] for i in range(k) for j in range(i))
            assert min(R)>=low[0] and tau>=low[1] and T>=low[2]   # lemme A verifie au passage
            S.add((min(R),tau,T))
        return {s for s in S if not any(all(x<=y for x,y in zip(t,s)) and t!=s for t in S)}
    return {low}
# ---------- fronts
def par(D):
    out={};b=None
    for (R,T) in sorted(D):
        if b is None or T<b: out[(R,T)]=D[(R,T)];b=T
    return out
def add(D,key,s):
    D.setdefault(key,set()).update(s)
leaf={}
for m,l in re.findall(r'm=(\d+) :.*?Pareto :((?: \(\d+,\d+\))+)',open('multigen.out').read()):
    leaf[int(m)]=[tuple(map(int,x)) for x in re.findall(r'\((\d+),(\d+)\)',l)]
def leaves(m):
    if m in leaf:return leaf[m]
    return [((m*m+2*m+503)//2,m+(m+3)*m*(m-1)//4)]
F={}
def merge(k,rho,tau,TB,size,label):
    """toutes les racines de type (k,rho,tau) avec k-1 enfants de tailles sommant a size ; rend front (R,T)"""
    # sac-a-dos : etat (nb, taille) -> front (S, U), U = somme T + tau*e2 ; enfants en ordre de taille
    return None
knap={}
def K(tau,c,s):
    """front (S, U) pour c enfants de taille totale s, passages tau"""
    if (tau,c,s) in knap:return knap[tau,c,s]
    D={}
    if c==1:
        for (R,T),st in F.get(s,{}).items(): add(D,(R,T),{(x,) for x in st})
    else:
        # dernier enfant = le plus grand (taille >= s/c)
        for a in range(max(5,-(-s//c)),s-5*(c-1)+1):
            if a%2==0:continue
            for (S,U),st in K(tau,c-1,s-a).items():
                for (R,T),sf in F[a].items():
                    k=(S+R,U+T+tau*S*R)
                    add(D,k,{tuple(sorted(x+(y,))) for x in st for y in sf})
    D=par(D);knap[tau,c,s]=D;return D
symc={}
def branch(m):
    D={}
    for R,T in leaves(m): add(D,(R,T),{'L%d(%d,%d)'%(m,R,T)})
    for (S,U),st in K(1,2,m-1).items(): add(D,(1+S,1+U+S),{'('+' '.join(x)+')' for x in st})
    for k in range(2,m):
        c=k-1
        if 5*c+k>m:break
        for q in range(1,m):
            n=k-2+2*q;s=m-n
            if s<5*c:break
            if (k,q) not in symc: symc[k,q]=sym(k,q)
            for rho,tau,TB in symc[k,q]:
                for (S,U),st in K(tau,c,s).items():
                    add(D,(rho+tau*S,TB+U+rho*S),{'[k%dq%d tau%d '%(k,q,tau)+' '.join(x)+']' for x in st})
    F[m]=par(D)
def g(n):
    if n in(14,20,26):return {14:2759,20:5864,26:9545}[n]
    return {4:(16*n*n-21*n-104)//2,0:(16*n*n+187*n-1460)//2,2:(16*n*n+395*n-1464)//2}[n%6]
low={n:None for n in range(10,NMAX+1,2)}
bl=dict((int(a),int(b)) for a,b in re.findall(r'N=(\d+) .*?t=(\d+)',open('multigen.out').read()))
for n in range(18,NMAX+1,2): bl[n]=bl[n-2]+comb(n-2,2)+(2*n-3)*(n//2+2)+2 if n not in bl else bl[n]
for m in range(5,NMAX-4,2): branch(m)
for n in range(10,NMAX+1,2):
    # tout graphe a pont a un bout de taille <= n/2
    best=None;st=set()
    for a in range(5,n//2+1,2):
        for (R,T),s in [((R,T),{'L%d(%d,%d)'%(a,R,T)}) for R,T in leaves(a)]:
            for (R2,T2),s2 in F[n-a].items():
                v=T+T2+R*R2
                if best is None or v<best:best=v;st=set()
                if v==best:st|={x+' - '+y for x in s for y in s2}
    print(n,'DP',best,'formule',g(n),'OK' if best==g(n) else '*** DIFF','sans pont >=',bl[n],'front',len(F.get(n-5,())),'structures(enracinees)',len(st),(sorted(st)[:2] if n<28 else ''),flush=True)
    # ---- minimiseurs non enracines : forme canonique de l'arbre decore, comparee aux arbres decores annonces
    def parse(s):
        i=0
        def node():
            nonlocal i
            if s[i]=='L':
                j=s.index(')',i)+1;t=s[i:j];i=j;return (t.split('(')[0],[])
            if s[i]=='(':
                i+=1;lab='v'
            else:
                j=i
                while s[i]!=' ' or not s[j:i].count('tau'):i+=1
                lab=s[j+1:i];i+=1
            ch=[]
            while s[i] not in ')]':
                if s[i]==' ':i+=1;continue
                ch.append(node())
            i+=1;return (lab,ch)
        return node()
    def canon(s):
        x,y=s.split(' - ');A=[];lab=[]
        def b(t):
            u=len(lab);lab.append(t[0]);A.append([])
            for c in t[1]:
                w=b(c);A[u].append(w);A[w].append(u)
            return u
        u=b(parse(x));v=b(parse(y));A[u].append(v);A[v].append(u)
        def c(u,p):return '('+lab[u]+''.join(sorted(c(w,u) for w in A[u] if w!=p))+')'
        return min(c(u,-1) for u in range(len(lab))),lab,A
    C={}
    for s in st: z=canon(s);C[z[0]]=z[1:]
    t,r=(n-10)//6,n%6
    for lab,A in C.values():
        q=lambda x:lab.count(x)
        los=[u for u in range(len(lab)) if lab[u].startswith('k')]
        if n in(14,20,26): assert q('L7')==0 and q('L5')==t+2 and q('v')==t and len(los)==1 and lab[los[0]].startswith('k2q2') and any(lab[w]=='L5' for w in A[los[0]])
        else: assert not los and q('v')==t and q('L7')=={4:0,0:1,2:2}[r] and q('L5')+q('L7')==t+2,(n,lab)
    # arbres decores engendres a part
    if n<=46:
        import networkx as nx
        S=set()
        if t==0:ts=[nx.path_graph(2)]
        else:
            ts=[]
            for I in (nx.nonisomorphic_trees(t) if t>1 else [nx.empty_graph(1)]):
                if max((d for _,d in I.degree()),default=0)<=3:
                    H=I.copy();z=t
                    for v in list(I):
                        for _ in range(3-I.degree(v)):H.add_edge(v,z);z+=1
                    ts.append(H)
        for H in ts:
            Lf=[v for v in H if H.degree(v)==1]
            for ch in itertools.combinations(Lf,{4:0,0:1,2:2}[r] if n not in(14,20,26) else 1):
                def c(u,p):return '('+('v' if H.degree(u)>1 else 'X' if u in ch else 'O')+''.join(sorted(c(w,u) for w in H[u] if w!=p))+')'
                S.add(min(c(u,-1) for u in H))
        assert len(S)==len(C),(n,len(S),len(C))
    print('      minimiseurs non isomorphes :',len(C),'(arbres decores : '+(str(len(S)) if n<=46 else '-')+')',flush=True)
