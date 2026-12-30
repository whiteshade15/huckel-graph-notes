"""Correspondance avec la numerotation de l'auteur (sites tries par coordonnees), refaite d'apres les coordonnees de la note."""
import itertools, numpy as np
from res2 import *
xi,y,z=.1837,.3077,.1173
S=set()
for s in itertools.product((1,-1),repeat=3):
    for h in (0,.5): S.add(tuple(round((a*xi+h)%1,4) for a in s))
for r in range(3):
    rot=lambda v:tuple(round(v[(k-r)%3]%1,4) for k in range(3))
    for a in (.25,.75): S.add(rot((a,0,.5)))
    for a,b in itertools.product((1,-1),repeat=2): S.add(rot((0,a*y,b*z))); S.add(rot((.5,.5+b*z,.5+a*y)))
AU=sorted(S); assert len(AU)==46
def near(p):
    d=[np.abs(np.array(p)-q).max() for q in XY]; i=int(np.argmin(d)); assert d[i]<.045 and sorted(d)[1]>.08,(p,sorted(d)[:3]); return i
A2M=[near(p) for p in AU]; assert sorted(A2M)==list(range(46))
AUC={p:A2M[i] for i,p in enumerate(AU)}
class Super:
    def __init__(s,H):
        s.H=np.array(H); s.inv=np.linalg.inv(s.H); s.n=round(abs(np.linalg.det(s.H))); R={}
        m=int(np.abs(s.H).sum())
        s.cells=[]
        for t in itertools.product(range(m+1),repeat=3):
            k=s.key(t)
            if k not in R: R[k]=len(R); s.cells.append(t)
            if len(R)==s.n: break
        assert len(R)==s.n; s.R=R
        s.N=46*s.n
        s.edges=[(s.id((a,t)),s.id((b,add(t,d)))) for t in s.cells for a,b,d in E]
        s.etype=[te(e) for t in s.cells for e in E]
        s.eid={}
        for x,t in enumerate(s.cells):
            for y_,(a,b,d) in enumerate(E): s.eid[(s.R[s.key(t)],y_)]=92*x+y_
        ke={e:i for i,e in enumerate(E)}
        s.ei=lambda u,v:(lambda k:s.eid[(s.R[s.key(u[1] if (k==(u[0],v[0],sub(v[1],u[1]))) else v[1])],ke[k])])(ekey(u,v))
        s.pent=[]; s.pt=[]
        for t in s.cells:
            for c in P5:
                c=[(j,add(w,t)) for j,w in c]; s.pent.append([s.ei(c[a],c[(a+1)%5]) for a in range(5)]); s.pt.append('T' if any(TY[j]=='c' for j,_ in c) else 'D')
    def key(s,t):
        f=np.array(t)@s.inv; f=f-np.floor(f+1e-9); return tuple(int(round(v*s.n))%s.n for v in f)
    def id(s,u): return s.R[s.key(u[1])]*46+u[0]
def analyse(S,col):
    """col : liste 0/1 ; renvoie (h total, P total, conditions 1,2,3, x)"""
    homo=[col[a]==col[b] for a,b in S.edges]; hp=[sum(homo[e] for e in p) for p in S.pent]
    c1=not any(h for h,t in zip(homo,S.etype) if t=='kk'); c2=all(v==1 for v in hp)
    n=[0]*S.N
    for h,t,(a,b) in zip(homo,S.etype,S.edges):
        if h and t=='ik': n[a if TY[a%46]=='i' else b]+=1
    c3=all(n[a]==1==n[b] for h,t,(a,b) in zip(homo,S.etype,S.edges) if t=='ii' and not h)
    ident=None
    x=sum((v-1)//2 for v,t in zip(hp,S.pt) if t=='D'); pairs=sum(v*(v-1)//2 for v in n); d=sum(h for h,t in zip(homo,S.etype) if t=='kk')
    gam={}
    for p,t in zip(S.pent,S.pt):
        if t=='T':
            ii=[e for e in p if S.etype[e]=='ii'][0]; gam[ii]=gam.get(ii,0)+sum(homo[e] for e in p if S.etype[e]=='ck')
    sl=[]
    for e,g in gam.items():
        a,b=S.edges[e]; sl.append(homo[e]+g/2+.75*(n[a]*(n[a]-1)//2+n[b]*(n[b]-1)//2)-1+(n[a]+n[b])/4)
    h=sum(homo); assert min(sl)>=0 and x>=pairs
    assert h==17*S.n+d/4+.75*(x-pairs)+sum(sl)   # identite exacte derriere la borne
    return h,sum(col),(c1,c2,c3)
