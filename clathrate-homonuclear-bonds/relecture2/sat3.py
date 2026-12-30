"""Theoreme 3 par SAT (certificat) : une maille, P=19, au plus 2 Pn-Pn -> UNSAT ; =3 -> SAT.
Puis CP-SAT : table par P et minimum de f."""
import json,time,sys
from corr import *
from pysat.card import CardEnc
from pysat.solvers import Solver
SC='./'
S=Super([[1,0,0],[0,1,0],[0,0,1]])
def cnf(P,k):
    top=46;cl=[];ev=[]
    for a,b in S.edges: top+=1;ev.append(top);cl.append([-(a+1),-(b+1),top])
    for lits,kk,f in ((list(range(1,47)),P,CardEnc.atleast),(ev,k,CardEnc.atmost)):
        c=f(lits,kk,top_id=top,encoding=1); top=max(top,c.nv); cl+=c.clauses
    return top,cl
for P,k in ((19,2),(19,3),(20,1),(20,2),(18,2),(18,3),(17,3),(17,4)):
    if P*4-0>0:
        nv,cl=cnf(P,k); s=Solver('cadical153',bootstrap_with=cl); t=time.time(); r=s.solve(); h=2*k+92-4*P
        print(f'P>={P}, Pn-Pn<={k} (h<={h} si P={P}) :','SAT' if r else 'UNSAT',round(time.time()-t,2),'s',flush=True)
        if (P,k)==(19,2):
            open(SC+'p19.cnf','w').write(f'p cnf {nv} {len(cl)}\n'+''.join(' '.join(map(str,c))+' 0\n' for c in cl))
            s=Solver('glucose4',bootstrap_with=cl,with_proof=True); assert not s.solve(); pr=s.get_proof(); open(SC+'p19.drat','w').write('\n'.join(pr)+'\n'); print('preuve DRAT',len(pr),'lignes',nv,'var',len(cl),'clauses')
