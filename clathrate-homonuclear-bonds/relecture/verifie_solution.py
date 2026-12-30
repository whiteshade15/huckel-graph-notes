import sys,json; sys.argv=['x','1']
from minimum import *; import egalite as eg
d=json.load(open('../scripts/solution.json')); H=d['H']
FR=np.array(frac); inv=np.linalg.inv(np.array(H,float))
# repere de la note -> le mien : transposition x<->y ; chaque site associe au plus proche
def mien(p):
    q=np.array([p[1],p[0],p[2]]); D=q-FR; D-=np.round(D); k=int(np.argmin((D**2).sum(1))); assert np.linalg.norm(D[k])<.06,np.linalg.norm(D[k]); return k,np.round(q-FR[k]-D[k]).astype(int)
sw=lambda t:np.array([t[1],t[0],t[2]])
UN=set()
def cle(k,t):  # t dans mon repere ; classe mod H transpose
    return k,reduc(tuple(int(v) for v in sw(t)),H)
for p,ty_,g in d['uns']:
    k,t=mien(p); assert T[k]==ty_; UN.add(cle(k,t+sw(g)))
assert len(UN)==len(d['uns'])
cells=list(itertools.product(range(1),range(1),range(4))); h=[0,0]
par=collections.Counter()
for g in cells:
    for e,(a,b) in enumerate(edges):
        x,y=[cle(p[0],np.array(p[1])+sw(g)) in UN for p in(a,b)]
        if x==y: h[x]+=1; par[et[e]]+=1
print('solution.json dans le reseau Voronoi : especes',len(UN),184-len(UN),'homo 0-0/1-1',h,'par type',dict(par),'par maille',sum(h)/4)
# composition forcee : B != 92 possible a h=68 ?
from pysat.card import CardEnc,EncType
src=eg.solve
for lab,fn in(('B<=91',lambda X:CardEnc.atmost(X,91,top_id=10**5,encoding=EncType.totalizer)),('B>=93',lambda X:CardEnc.atleast(X,93,top_id=10**5,encoding=EncType.totalizer))):
    # injecte la contrainte via decide
    old=eg.decide
    def dec(H,old=old,fn=fn):
        r=old(H); [r[0].add_clause(c) for c in fn(list(range(1,185))).clauses]; return r
    eg.decide=dec; ans=[]
    for K in hnf(4):
        # sans la brisure de symetrie x0=0 : A<->B relie les deux cas, on teste les deux
        ans.append(bool(eg.solve(K)))
    eg.decide=old; print(lab,'possible a 17/maille sur un des 35 reseaux d\'indice 4 ?',any(ans))
