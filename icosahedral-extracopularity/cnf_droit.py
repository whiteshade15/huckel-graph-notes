# Angle droit : graphe des droites sans C4 sur l sommets, d droites doublées (poids 2), autres poids 1.
# Contrainte : somme des w_a*w_b sur les arêtes >= B. Poids par copies équivalentes de la variable d'arête.
import sys, itertools
from pysat.card import CardEnc, EncType
l=int(sys.argv[1]); d=int(sys.argv[2]); B=int(sys.argv[3]); out=sys.argv[4]
var={}; c=0
for a,b in itertools.combinations(range(l),2): c+=1; var[a,b]=var[b,a]=c
cl=[]
for a,b in itertools.combinations(range(l),2):
    for c1,c2 in itertools.combinations([z for z in range(l) if z not in (a,b)],2):
        cl.append([-var[a,c1],-var[b,c1],-var[a,c2],-var[b,c2]])   # pas de C4 a-c1-b-c2
w=[2]*d+[1]*(l-d); lits=[]
for a,b in itertools.combinations(range(l),2):
    lits.append(var[a,b])
    for r in range(w[a]*w[b]-1):
        c+=1; cl.append([-c,var[a,b]]); cl.append([c,-var[a,b]]); lits.append(c)
card=CardEnc.atleast(lits=lits,bound=B,top_id=c,encoding=EncType.seqcounter)
cl+=card.clauses; nv=max(c,card.nv)
with open(out,'w') as f:
    f.write(f"p cnf {nv} {len(cl)}\n")
    for k in cl: f.write(' '.join(map(str,k))+' 0\n')
