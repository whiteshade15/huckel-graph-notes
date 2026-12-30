"""Reseau hote du clathrate I = sommets/aretes du diagramme de Voronoi de A15 (independant de scripts/)."""
import numpy as np, itertools, collections
from fractions import Fraction as F
from scipy.spatial import Voronoi
h,q=.5,.25
A15=np.array([[0,0,0],[h,h,h],[q,0,h],[3*q,0,h],[h,q,0],[h,3*q,0],[0,h,q],[0,h,3*q]])
R=3
P=np.array([a+np.array(t) for t in itertools.product(range(-R,R+1),repeat=3) for a in A15])
V=Voronoi(P)
def red(x):
    c=np.floor(np.array(x)+1e-7).astype(int); return tuple(np.round(x-c,5)),tuple(int(v) for v in c)
inside=lambda x: np.all(np.abs(x-0.5)<1.9)
ids={}
for x in V.vertices:
    if np.all((x>-1e-7)&(x<1-1e-7)): ids.setdefault(red(x)[0],len(ids))
S=len(ids)
def lab(v):
    f,c=red(V.vertices[v]); return (ids[f],c)
def sh(p,t): return (p[0],tuple(a+b for a,b in zip(p[1],t)))
faces=set();edges=set()
for rv in V.ridge_vertices:
    if -1 in rv or not all(inside(V.vertices[v]) for v in rv): continue
    L=[lab(v) for v in rv]
    # representant canonique par translation du cycle
    def canon(L,cyc):
        best=None
        for p in L:
            t=tuple(-a for a in p[1]); M=[sh(z,t) for z in L]
            k=tuple(sorted(M)); 
            if best is None or k<best[0]: best=(k,M)
        return best
    k,M=canon(L,1); faces.add((k,tuple(M)) if not any(k==f[0] for f in faces) else next(f for f in faces if f[0]==k))
    for a,b in zip(L,L[1:]+L[:1]):
        k,M=canon([a,b],0); edges.add(k)
edges=sorted(edges); faces=[f[1] for f in sorted(faces)]
eid={e:i for i,e in enumerate(edges)}
def ekey(a,b):
    c=[]
    for p in(a,b):
        t=tuple(-x for x in p[1]); c.append(tuple(sorted([sh(a,t),sh(b,t)])))
    return eid[min(c)]
pent=[f for f in faces if len(f)==5]; hexa=[f for f in faces if len(f)==6]
frac=[k for k,_ in sorted(ids.items(),key=lambda z:z[1])]
nb=collections.defaultdict(list)
for i,(a,b) in enumerate(edges):
    nb[a[0]].append((b[0],tuple(y-x for x,y in zip(a[1],b[1])),i)); nb[b[0]].append((a[0],tuple(y-x for x,y in zip(b[1],a[1])),i))
# type de site par nb de pentagones/hexagones et symetrie : c = sites a coordonnees multiples de 1/4
def typ(s):
    x=np.array(frac[s])*4
    if np.allclose(x,np.round(x),atol=1e-3): return 'c'
    y=[min(v,1-v) for v in frac[s]]; y=[min(v,.5-v) for v in y]
    return 'i' if max(y)-min(y)<1e-3 else 'k'
T=[typ(s) for s in range(S)]
et=[''.join(sorted(T[a[0]]+T[b[0]])) for a,b in edges]
fe=[[ekey(a,b) for a,b in zip(f,f[1:]+f[:1])] for f in faces]
if __name__=='__main__':
    print('sites',S,collections.Counter(T),'aretes',len(edges),collections.Counter(et),'degres',set(len(v) for v in nb.values()))
    print('faces',collections.Counter(map(len,faces)))
    # tous les 5-cycles du graphe infini
    cyc=set();c3=0
    for s in range(S):
        def rec(path):
            global c3
            p=path[-1]
            for (t,d,_) in nb[p[0]]:
                z=sh((t,p[1]),d)
                if z==path[0] and len(path) in(3,4): c3+=1
                if z==path[0] and len(path)==5:
                    cyc.add(min(tuple(sorted(sh(w,tuple(-v for v in u[1])) for w in path)) for u in path))
                elif z not in path and len(path)<5: rec(path+[z])
        rec([(s,(0,0,0))])
    pk={min(tuple(sorted(sh(w,tuple(-v for v in u[1])) for w in f)) for u in f) for f in pent}
    print('5-cycles du graphe',len(cyc),'= faces pentagonales',cyc==pk,'; cycles 3/4:',c3)
    print('pentagones',collections.Counter((''.join(sorted(T[p[0]] for p in f)),''.join(sorted(et[e] for e in [ekey(a,b) for a,b in zip(f,f[1:]+f[:1])]))) for f in pent))
    inc=collections.defaultdict(collections.Counter)
    for f in pent:
        ty='T' if 'c' in [T[p[0]] for p in f] else 'D'
        for a,b in zip(f,f[1:]+f[:1]): inc[ekey(a,b)][ty]+=1
    print('F1',collections.Counter((et[e],tuple(sorted(inc[e].items()))) for e in range(len(edges))))
    # F2
    r=collections.Counter()
    for s in range(S):
        if T[s]!='i': continue
        ik=[e for *_,e in nb[s] if et[e]=='ik']; r['deg',tuple(sorted(et[e] for *_,e in nb[s]))]+=1
        for a,b in itertools.combinations(ik,2):
            r['paire dans D',sum(1 for f in pent if 'c' not in [T[p[0]] for p in f] and {a,b}<={ekey(x,y) for x,y in zip(f,f[1:]+f[:1])})]+=1
    print('F2',r)
    r=collections.Counter()
    for e in range(len(edges)):
        if et[e]=='ii':
            Ts=[[ekey(x,y) for x,y in zip(f,f[1:]+f[:1])] for f in pent]; Ts=[t for t in Ts if e in t]
            iks=[z for t in Ts for z in t if et[z]=='ik']; r[len(Ts),len(iks),len(set(iks))]+=1
    print('autour ii (nb T, nb ik, ik distinctes)',r)
    # verification exhaustive des pas locaux (2^5 par D, 2^11 par etoile ii)
    bad=0;eq=collections.Counter();badD=0
    for f in pent:
        if 'c' in [T[p[0]] for p in f]: continue
        for col in itertools.product((0,1),repeat=5):
            hm=[int(col[j]==col[(j+1)%5]) for j in range(5)]; n=sum(hm)
            pairs=sum(1 for j in range(5) if T[f[j][0]]=='i' and hm[j] and hm[j-1])
            badD+= n%2==0 or (n-1)//2<pairs
    for e,(a,b) in enumerate(edges):
        if et[e]!='ii': continue
        # etoile : pentagones T contenant l'arete relevee
        st=[]
        for f in pent:
            for x,y in zip(f,f[1:]+f[:1]):
                if ekey(x,y)==e:
                    for u,v in((x,y),(y,x)):
                        t=tuple(p-q for p,q in zip(a[1],u[1]))
                        if u[0]==a[0] and sh(v,t)==b: st.append([sh(z,t) for z in f])
        sites=sorted({z for f in st for z in f}); ix={z:i for i,z in enumerate(sites)}
        assert len(st)==3 and len(sites)==11,(len(st),len(sites))
        for col in itertools.product((0,1),repeat=11):
            g=0;ik={}
            for f in st:
                for x,y in zip(f,f[1:]+f[:1]):
                    hm=int(col[ix[x]]==col[ix[y]]); ty=et[ekey(x,y)]
                    if ty=='ck': g+=hm
                    if ty=='ik': ik[frozenset((x,y))]=hm
            n=[sum(v for k,v in ik.items() if z in k) for z in(a,b)]; u=int(col[ix[a]]==col[ix[b]])
            lhs=4*u+2*g+3*sum(k*(k-1)//2 for k in n); rhs=4-sum(n)
            bad+=lhs<rhs
            if lhs==rhs:
                per=tuple(sorted(sum(v for k,v in ik.items() if k<=set(f)) for f in st)); eq[u,tuple(n),g,per]+=1
    print('violations D/(2):',badD,' violations (3):',bad,' egalites (u,n,gamma,ik par T):',dict(eq))
