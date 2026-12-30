# Cherche un coloriage a exactement 17 liaisons homo par maille dans la supermaille de matrice H (lignes = periodes, triangulaire sup.)
# necessite python-sat ; usage : cherche.py  -> ecrit solution.json
import json,sys,itertools
from collections import Counter
from pysat.solvers import Cadical153
from reseau import *
C=cycles(); PENT,HEXA=C[5],C[6]
def red(H,t):
    t=list(t)
    for k in range(3):
        q=t[k]//H[k][k]; t=[x-q*y for x,y in zip(t,H[k])]
    return tuple(t)
plus=lambda a,b: tuple(x+y for x,y in zip(a,b))
def aretes_cycle(b):
    s=dict.fromkeys(b); return [(u,v) for u,v in itertools.combinations(b,2) if any(j==v[0] and plus(u[1],t)==v[1] for j,t in N[u[0]])]
AC={b:aretes_cycle(b) for L in C for b in C[L]}
def resout(H,P=None,quota=None):
    G=list(itertools.product(*[range(H[k][k]) for k in range(3)])); X={(i,g):1+n for n,(i,g) in enumerate(itertools.product(range(46),G))}
    top=len(X); Z={}; cl=[]; inc={}
    w=lambda u,g:(u[0],red(H,plus(u[1],g)))
    for b,E in AC.items():
        for g in G:
            L=[]
            for u,v in E:
                k=frozenset((w(u,g),w(v,g)))
                if len(k)<2: return None
                if k not in Z:
                    top+=1; Z[k]=top; x,y=[X[q] for q in k]; z=top; cl+=[[x,y,z],[-x,-y,z],[x,-y,-z],[-x,y,-z]]
                    for q in k: inc.setdefault(q,[]).append(top)
                    if all(TY[q[0]]=='k' for q in k): cl.append([-z])
                L.append(Z[k])
            if len(b)==5: cl.append(L); cl+=[[-p,-q] for p,q in itertools.combinations(L,2)]
    assert len(Z)==92*len(G)
    for q in inc:
        if TY[q[0]]=='i': cl.append(inc[q])
    if P is not None:
        from pysat.card import CardEnc,EncType
        cl+=CardEnc.equals(list(X.values()),P,top_id=top,encoding=EncType.totalizer).clauses
    s=Cadical153(bootstrap_with=cl)
    if not s.solve(): return False
    m={x for x in s.get_model() if x>0}; return {q:int(X[q] in m) for q in X}
def bilan(H,col):
    h=Counter(); G={g for _,g in col}
    for (i,g),x in col.items():
        for j,t in N[i]:
            y=col[j,red(H,plus(g,t))]
            if x==y: h[x]+=1
    return h[0]//2,h[1]//2
if __name__=="__main__":
    H=None
    for a,d in((1,1),(1,2),(2,1),(1,4),(2,2),(4,1)):
        if 4%(a*d): continue
        f=4//(a*d)
        for b,c,e in itertools.product(range(d),range(f),range(f)):
            K=[[a,b,c],[0,d,e],[0,0,f]]; r=resout(K)
            if r: print("periodes",K,"liaisons homo (0-0,1-1)",bilan(K,r),"nombre de 1:",sum(r.values())); H=H or (K,r)
    K,r=H; json.dump({"H":K,"uns":[[list(P[i]),TY[i],list(g)] for (i,g),x in r.items() if x]},open(__file__.rsplit('/',1)[0]+'/solution.json','w'))
    print("compositions possibles (nombre de 1 sur 184) :",[q for q in range(80,105) if resout(K,q)])
