# CNF : graphe à n sommets sans K_{2,3} avec au moins E arêtes. Option deg6 : brisure de symétrie sûre (voir plus bas).
import sys, itertools
from pysat.card import CardEnc, EncType
n=int(sys.argv[1]); E=int(sys.argv[2]); out=sys.argv[3]
var={}; c=0
for i,j in itertools.combinations(range(n),2):
    c+=1; var[i,j]=var[j,i]=c
cl=[]
for u,v in itertools.combinations(range(n),2):
    others=[w for w in range(n) if w not in (u,v)]
    for t in itertools.combinations(others,3):
        cl.append([-var[u,w] for w in t]+[-var[v,w] for w in t])
# Brisure de symétrie sûre (option) : si 2E > 5n, un sommet a degré >= 6 ; on le nomme 0 et ses voisins 1..6.
if len(sys.argv)>4 and sys.argv[4]=='deg6':
    assert 2*E>5*n
    for i in range(1,7): cl.append([var[0,i]])
lits=[var[i,j] for i,j in itertools.combinations(range(n),2)]
card=CardEnc.atleast(lits=lits,bound=E,top_id=c,encoding=EncType.seqcounter)
cl+=card.clauses; nv=max(c,card.nv)
with open(out,'w') as f:
    f.write(f"p cnf {nv} {len(cl)}\n")
    for k in cl: f.write(' '.join(map(str,k))+' 0\n')
print(nv,len(cl))
