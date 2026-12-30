"""Reseau type I reconstruit comme dual (Delaunay) de A15 ; aucune ligne reprise de l'auteur.
Sommet = tetraedre de 4 atomes A15 (atome, maille), a translation pres ; liaison = face triangulaire commune."""
import itertools, numpy as np
from scipy.spatial import Delaunay
from collections import Counter, defaultdict
A=[(0,0,0),(.5,.5,.5)]
for r in range(3):
    for a in (.25,.75):
        v=[a,.5,0]; A.append(tuple(v[(k-r)%3] for k in range(3)))
A=np.array(A); H=range(-2,4)
pts=[(i,t) for t in itertools.product(H,repeat=3) for i in range(8)]
X=np.array([A[i]+np.array(t) for i,t in pts]); D=Delaunay(X)
def canon(s):
    s=sorted(s); t0=s[0][1]
    # translation de reference : celle du plus petit atome (indice), departage par translation
    return tuple(sorted((i,tuple(a-b for a,b in zip(t,t0))) for i,t in s)),t0
def centre(s):
    q=np.array([A[i]+np.array(t) for i,t in s]); M=2*(q[1:]-q[0]); return np.linalg.solve(M,(q[1:]**2).sum(1)-(q[0]**2).sum())
raw={}; 
for sx in D.simplices:
    s=[pts[i] for i in sx]
    if not np.all(np.abs(X[sx]-.5)<2.2): continue
    c=centre(s)
    if np.all(np.abs(c-.5)<1.6): raw[frozenset(s)]=c
def vol(s):
    q=np.array([A[i]+np.array(t) for i,t in s]); return abs(np.linalg.det(q[1:]-q[0]))/6
assert min(vol(s) for s in raw)>1e-3
# representants : circumcentre dans [0,1)^3
def cell(c): return tuple(int(np.floor(x+1e-7)) for x in c)
rep=[s for s,c in raw.items() if cell(c)==(0,0,0)]
XY=[raw[s] for s in rep]; o=sorted(range(len(rep)),key=lambda i:tuple(np.round(XY[i],5)))
rep=[rep[i] for i in o]; XY=[XY[i]%1 for i in o]; n=len(rep); assert n==46
idx={}
def red(s):
    t=cell(centre(sorted(s))); return frozenset((i,tuple(a-b for a,b in zip(u,t))) for i,u in s),t
idx={s:i for i,s in enumerate(rep)}
faces=defaultdict(list)
for s in raw:
    for f in itertools.combinations(sorted(s),3): faces[f].append(s)
NB=[]
for i,s in enumerate(rep):
    L=[]
    for f in itertools.combinations(sorted(s),3):
        o=[q for q in faces[f] if q!=s]; assert len(o)==1
        r,t=red(o[0]); L.append((idx[r],t))
    NB.append(L)
for i in range(n):
    for j,t in NB[i]: assert (i,tuple(-x for x in t)) in NB[j]
# types : c = 4 atomes de site 6d dont ... -> par nombre d'atomes 2a dans le tetraedre et par orbite
def typ(x):
    x=np.asarray(x); d=lambda a:abs((a-round(a)))
    if all(min(d(v),d(v-.5),d(v-.25),d(v-.75))<1e-6 for v in x): return 'c'
    if any(d(v)<1e-6 or d(v-.5)<1e-6 for v in x): return 'k'
    return 'i'
TY=[typ(x) for x in XY]
add=lambda a,b:tuple(x+y for x,y in zip(a,b)); sub=lambda a,b:tuple(x-y for x,y in zip(a,b)); O=(0,0,0)
def ekey(u,v): return min((u[0],v[0],sub(v[1],u[1])),(v[0],u[0],sub(u[1],v[1])))
E=sorted({ekey((i,O),q) for i in range(n) for q in NB[i]}); assert len(E)==92
te=lambda e:''.join(sorted(TY[e[0]]+TY[e[1]]))
def nb(u): return [(j,add(u[1],t)) for j,t in NB[u[0]]]
# pentagones (5-cycles), a translation pres
P5={}
def rec(ch):
    if len(ch)==5:
        if ch[0] in nb(ch[-1]): yield tuple(ch)
        return
    for w in nb(ch[-1]):
        if w not in ch: yield from rec(ch+[w])
for i in range(n):
    for c in rec([(i,O)]):
        k=min(tuple(sorted((j,sub(t,b[1])) for j,t in c)) for b in c); P5.setdefault(k,c)
P5=list(P5.values())
if __name__=='__main__':
    print(Counter(TY),Counter(map(te,E)))
    print('5-cycles',Counter(''.join(sorted(TY[j] for j,_ in c)) for c in P5))
    inc=defaultdict(Counter)
    for c in P5:
        ty='T' if any(TY[j]=='c' for j,_ in c) else 'D'
        for a in range(5): inc[ekey(c[a],c[(a+1)%5])][ty]+=1
    print('F1',Counter((te(e),tuple(sorted(inc[e].items()))) for e in E))
    pr=Counter()
    for c in P5:
        for a in range(5):
            u,v,w=c[a-1],c[a],c[(a+1)%5]
            if TY[v[0]]=='i' and TY[u[0]]==TY[w[0]]=='k': 
                assert all(TY[j]!='c' for j,_ in c); pr[(v[0],frozenset([sub(u[1],v[1])+(u[0],),sub(w[1],v[1])+(w[0],)]))]+=1
    print('F2 paires',len(pr),set(pr.values()))
    print([tuple(np.round(XY[TY.index(t)],4)) for t in 'cik'])
