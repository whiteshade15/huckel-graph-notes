"""Existe-t-il h=17n ? Condition necessaire et suffisante : kk toutes hetero, chaque pentagone D exactement 1 homo, chaque etoile ii dans un des 2 types d'egalite (relevee exhaustivement dans reseau_voronoi.py)."""
import sys; ns=eval(sys.argv[1]); sys.argv=['x','1']
from minimum import *
from pysat.solvers import Cadical153
from pysat.card import CardEnc
def decide(H):
    cells,E,f=quotient(H); id={}
    X=lambda v:id.setdefault(v,len(id)+1)
    for s in range(46):
        for c in cells: X((s,c))
    top=len(id); S=Cadical153(); y={}
    ne=len(cells)
    ind={}
    for k,(a,b) in enumerate(E):
        top+=1;y[k]=top;z=top;ty=et[k//ne]
        if a==b: S.add_clause([z])
        else:
            A,B=X(a),X(b)
            for c in([A,B,z],[-A,-B,z],[A,-B,-z],[-A,B,-z]): S.add_clause(c)
        ind.setdefault((frozenset((a,b))),k)
        if ty=='kk': S.add_clause([-z])
    # D : exactement 1 homo (sur le pentagone releve => par arete)
    nbk={}
    for g in f:
        hs=[(y[ind[frozenset((a,b))]],et[ind[frozenset((a,b))]//ne]) for a,b in zip(g,g[1:]+g[:1])]
        if 'c' in [T[p[0]] for p in g]:
            u=[h_ for h_,t in hs if t=='ii'][0]; o=[h_ for h_,t in hs if t!='ii']
            L=[h_ for h_,t in hs]; S.add_clause(L)     # exactement 1 homo dans chaque T aussi
            for a,b in itertools.combinations(L,2): S.add_clause([-a,-b])
            nbk.setdefault(u,[]).append([h_ for h_,t in hs if t=='ik'])
        else:
            L=[h_ for h_,t in hs]; S.add_clause(L)
            for a,b in itertools.combinations(L,2): S.add_clause([-a,-b])
    return S,X,y,E,cells,nbk
def solve(H):
    S,X,y,E,cells,_=decide(H); ne=len(cells)
    # u=0 : exactement une ik homo a chaque bout
    for s in range(46):
        if T[s]!='i': continue
        for c in cells:
            iks=[];u=None
            for t,d,e in nb[s]:
                a,b=edges[e]
                # retrouver copie de l'arete e incidente a (s,c)
                off=a[1] if a[0]==s and tuple(q-p for p,q in zip(a[1],b[1]))==d else b[1]
                k=e*ne+cells.index(reduc(tuple(p-q for p,q in zip(c,off)),H))
                assert (s,c) in E[k]
                if et[e]=='ii': u=y[k]
                else: iks.append(y[k])
            S.add_clause([u]+iks)
            for a,b in itertools.combinations(iks,2): S.add_clause([-a,-b])
    S.add_clause([-X((0,cells[0]))])
    if not S.solve(): return None
    M=S.get_model(); col={v:M[X(v)-1]>0 for v in itertools.product(range(46),cells)}
    return col,sum(col[a]==col[b] for a,b in E),sum(col.values())
if __name__=='__main__':
    for n in ns:
        cl={}
        for H in hnf(n): cl[signature(H)]=cl.get(signature(H),0)+1
        ok=[];t=time.time()
        for H in cl:
            r=solve(H)
            if r: assert r[1]==17*n,(H,r[1]); ok.append((H,cl[H],r[1],r[2]))
        print(n,'sous-reseaux',sum(cl.values()),'classes',len(cl),'avec h=17n:',[(o[0],'x',o[1],'h=',o[2],'B=',o[3]) for o in ok],f'{time.time()-t:.1f}s',flush=True)
