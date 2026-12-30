"""Certificat : pour tout arrangement periodique, h + mu*P >= 20 + 19*mu (mu = 1 et mu = 13/10).
h = liaisons homo par maille, P = atomes Pn par maille. Bibliotheque standard seule. Entiers exacts."""
import json,os,sys,itertools
from collections import Counter
ici=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.dirname(ici))
from reseau import N,P,TY
add=lambda a,b: tuple(x+y for x,y in zip(a,b)); sub=lambda a,b: tuple(x-y for x,y in zip(a,b))
# 1. symetries de Pm-3n : elles preservent le graphe et sont transitives sur chaque type de site et de liaison
def loc(x):
    for i,p in enumerate(P):
        t=tuple(round(a-b) for a,b in zip(x,p))
        if all(abs(a-b-c)<1e-3 for a,b,c in zip(x,p,t)): return i,t
def aret(u,v):
    a=(u[0],v[0],sub(v[1],u[1])); b=(v[0],u[0],sub(u[1],v[1])); return min(a,b)
G=[]
for pe in itertools.permutations(range(3)):
    for sg in itertools.product((1,-1),repeat=3):
        for sh in (0,.5):
            im=[loc([sg[k]*p[pe[k]]+sh for k in range(3)]) for p in P]
            if None in im: continue
            def act(u,im=im,pe=pe,sg=sg): return im[u[0]][0],add(im[u[0]][1],tuple(sg[k]*u[1][pe[k]] for k in range(3)))
            G.append(act)
O=(0,0,0); E={aret((i,O),(j,t)) for i in range(46) for j,t in N[i]}; assert len(G)==48 and len(E)==92
tl=lambda e:''.join(sorted((TY[e[0]],TY[e[1]])))
for g in G: assert {aret(g((a,O)),g((b,t))) for a,b,t in E}==E
nS=Counter(TY); nE=Counter(map(tl,E))
for ty in nS:
    i=TY.index(ty); assert len({g((i,O))[0] for g in G})==nS[ty]
for ty in nE:
    a,b,t=next(e for e in E if tl(e)==ty); assert len({aret(g((a,O)),g((b,t))) for g in G})==nE[ty]
print("groupe d'ordre 48, transitif sur les types :",dict(nS),dict(nE))
# 2. minimum exact de la fonction locale par elimination de variables
def minimum(n,W,A):
    F=[({v},{(x,):W[v]*x for x in (0,1)},(v,)) for v in range(n)]
    F=[((v,),{(0,):0,(1,):W[v]}) for v in range(n)]+[((u,v),{(x,y):w*(x==y) for x in (0,1) for y in (0,1)}) for u,v,w in A]
    reste=set(range(n)); cte=0; larg=0
    while reste:
        def cout(v): return len({x for f in F if v in f[0] for x in f[0]})
        v=min(reste,key=lambda v:(cout(v),v)); reste.discard(v)
        mes=[f for f in F if v in f[0]]; F=[f for f in F if v not in f[0]]
        vs=sorted({x for f in mes for x in f[0]}-{v}); larg=max(larg,len(vs)); ix={x:k for k,x in enumerate(vs)}
        idx=[([ix.get(x,-1) for x in f[0]],f[1]) for f in mes]; T={}
        for a in itertools.product((0,1),repeat=len(vs)):
            T[a]=min(sum(t[tuple(b if k<0 else a[k] for k in q)] for q,t in idx) for b in (0,1))
        if vs: F.append((tuple(vs),T))
        else: cte+=T[()]
    return cte,larg
for fn in ('poids-mu1.json','poids-mu1.3.json'):
    d=json.load(open(os.path.join(ici,fn))); a,b=d['mu']; D=d['D']; S=[(i,tuple(t)) for i,t,_ in d['sites']]; W=[w for *_,w in d['sites']]
    assert len(set(S))==len(S)
    for u,v,_ in d['aretes']: assert (S[v][0],sub(S[v][1],S[u][1])) in N[S[u][0]]
    assert len({frozenset(e[:2]) for e in d['aretes']})==len(d['aretes'])
    s=Counter(); e=Counter()
    for (i,_),w in zip(S,W): s[TY[i]]+=w
    for u,v,w in d['aretes']: e[tl((S[u][0],S[v][0]))]+=w
    assert all(b*s[t]==a*D*nS[t] for t in nS),s
    assert all(e[t]==D*nE[t] for t in nE),e
    m,l=minimum(len(S),W,d['aretes'])
    assert b*m==(20*b+19*a)*D,(m,D)
    print(f"mu={a}/{b} : amas de {len(S)} sites et {len(d['aretes'])} liaisons, minimum {m}/{D} = 20+19*mu (largeur {l}) : ok")
# 3. l'ordre 2x2x2 a 152 Pn, 16 Pn-Pn, 160 homo
d=json.load(open(os.path.join(ici,'ordre-222.json'))); U={(i,tuple(t)) for i,t in d['Pn']}; pp=tt=0
for g in itertools.product((0,1),repeat=3):
    for i in range(46):
        for j,t in N[i]:
            x=(i,g) in U; y=(j,tuple(k%2 for k in add(g,t))) in U; pp+=x and y; tt+=not x and not y
print("2x2x2 :",len(U),"Pn ; Pn-Pn",pp//2,"; T-T",tt//2,"; homo par maille",(pp+tt)/16); assert len(U)==152 and pp==32 and tt==288
