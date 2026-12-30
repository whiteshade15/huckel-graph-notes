"""Minimum exact (CP-SAT) du nb de liaisons homo sur R^3/L pour TOUS les sous-reseaux L d'indice n (formes HNF).
Modele: xor par arete, sans rien de la preuve ; seule coupe ajoutee : >=1 homo par cycle impair (evidente). Usage: minimum.py n [tmax] [sansCoupe]"""
import sys,itertools,time,json
from ortools.sat.python import cp_model
from reseau_voronoi import *
n=int(sys.argv[1]);tmax=float(sys.argv[2]) if len(sys.argv)>2 else 120;cut=len(sys.argv)<4
def hnf(n):
    for a in range(1,n+1):
        if n%a: continue
        for b in range(1,n//a+1):
            if (n//a)%b: continue
            c=n//a//b
            for p in range(b):
                for q_ in range(c):
                    for r in range(c): yield (a,p,q_),(0,b,r),(0,0,c)
def reduc(t,H):
    t=list(t)
    for i in range(3):
        k=t[i]//H[i][i]; t=[x-k*y for x,y in zip(t,H[i])]
    return tuple(t)
def quotient(H):
    cells=[c for c in itertools.product(range(H[0][0]),range(H[1][1]),range(H[2][2]))]
    v=lambda p,t:(p[0],reduc(tuple(x+y for x,y in zip(p[1],t)),H))
    E=[(v(a,t),v(b,t)) for a,b in edges for t in cells]
    f=[[v(p,t) for p in g] for g in pent for t in cells]
    return cells,E,f
def signature(H): # classes sous le groupe ponctuel (rotations cycliques+signes+ transpositions+glissement 4bar: on n'utilise que m-3, sur)
    best=None
    for perm in((0,1,2),(1,2,0),(2,0,1)):
        for s in itertools.product((1,-1),repeat=3):
            M=[[s[j]*r[perm[j]] for j in range(3)] for r in H]
            # HNF de M
            M=[list(r) for r in M]
            for c in range(3):
                while True:
                    nz=[r for r in range(c,3) if M[r][c]]
                    p=min(nz,key=lambda r:abs(M[r][c])); M[c],M[p]=M[p],M[c]
                    if M[c][c]<0: M[c]=[-x for x in M[c]]
                    for r in range(c+1,3):
                        k=M[r][c]//M[c][c]; M[r]=[x-k*y for x,y in zip(M[r],M[c])]
                    if not any(M[r][c] for r in range(c+1,3)): break
            for c in(1,2):
                for r in range(c):
                    k=M[r][c]//M[c][c]; M[r]=[x-k*y for x,y in zip(M[r],M[c])]
            t=tuple(map(tuple,M)); best=t if best is None or t<best else best
    return best
def resout(H,tmax):
    cells,E,f=quotient(H); m=cp_model.CpModel()
    x={(s,c):m.NewBoolVar('') for s in range(46) for c in cells}; e={}
    y=[]
    for a,b in E:
        z=m.NewBoolVar(''); y.append(z)
        if a==b: m.Add(z==1); continue
        m.AddBoolOr(x[a],x[b],z);m.AddBoolOr(x[a].Not(),x[b].Not(),z);m.AddBoolOr(x[a],x[b].Not(),z.Not());m.AddBoolOr(x[a].Not(),x[b],z.Not())
    if cut:
        for i in range(48):
            for j in range(len(cells)):
                # aretes homologues : on retrouve l'indice par (arete, translation)
                pass
        ind={}
        for k,(a,b) in enumerate(E): ind.setdefault(frozenset((a,b)),[]).append(k)
        for g in f:
            hs=[]
            for a,b in zip(g,g[1:]+g[:1]):
                L=ind[frozenset((a,b))]; hs.append(y[L[0]])   # aretes paralleles : meme valeur
            m.Add(sum(hs)>=1)
    m.Add(x[0,cells[0]]==0)
    m.Minimize(sum(y)); s=cp_model.CpSolver(); s.parameters.num_workers=3; s.parameters.max_time_in_seconds=tmax
    st=s.Solve(m); sol={k:s.Value(v) for k,v in x.items()} 
    chk=sum(sol[a]==sol[b] for a,b in E); assert chk==round(s.ObjectiveValue())
    return s.StatusName(st),chk,s.BestObjectiveBound(),sum(sol.values()),sol
if __name__=='__main__':
    cl={}
    tot=0
    for H in hnf(n): tot+=1; cl.setdefault(signature(H),0); cl[signature(H)]+=1
    print(f'indice {n}: {tot} sous-reseaux, {len(cl)} classes m-3',flush=True)
    for H in sorted(cl):
        t=time.time(); st,v,b,k,_=resout(H,tmax)
        print(H,'x',cl[H],st,'homo',v,'borne',b,'soit',v/n,'par maille; B=',k,f'{time.time()-t:.1f}s',flush=True)
