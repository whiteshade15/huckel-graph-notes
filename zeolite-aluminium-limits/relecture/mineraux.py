"""1) maximum avec la seule contrainte 'au plus un Al par anneau de 5' (sans regle L), mailles 111/211/121/112
2) nombre minimal d'anneaux de 5 a deux Al ou plus, sous la regle L, a composition donnee"""
import json,itertools,sys
from ortools.sat.python import cp_model
from controle import cycles5,voisins
from mailles import opt
D='../scripts/donnees/'
def viol(k,al,H,tl=25):
    d=json.load(open(D+k+'-T.json')); n=d['n']; N=[[(j,tuple(t)) for j,t in x] for x in d['voisins']]; m=cp_model.CpModel(); G=list(itertools.product(*map(range,H)))
    X={(i,)+g:m.NewBoolVar('') for i in range(n) for g in G}; at=lambda v,g:X[(v[0],)+tuple((a+b)%h for a,b,h in zip(v[1:],g,H))]; Y=[]
    for g in G:
        for i in range(n):
            for v in voisins(N,(i,0,0,0)): m.AddBoolOr([at((i,0,0,0),g).Not(),at(v,g).Not()])
        for c in cycles5(N):
            y=m.NewBoolVar(''); Y.append(y); m.Add(sum(at(v,g) for v in c)<=1+y)
    m.Add(sum(X.values())==round(al*len(G))); m.Minimize(sum(Y)); s=cp_model.CpSolver(); s.parameters.max_time_in_seconds=tl; s.parameters.num_workers=4; st=s.Solve(m)
    if st==cp_model.INFEASIBLE: return 'infaisable'
    return f'{s.ObjectiveValue()/len(G):g} (borne {s.BestObjectiveBound()/len(G):g}, {s.StatusName(st)})'
if __name__=='__main__':
    for k in ('MOR','FER','YUG','HEU','MAZ','BIK'):
        d=json.load(open(D+k+'-T.json')); print(k,'regle T',d['valeur'][0],'| anneaux de 5 seuls, sans L :',[(H,)+opt(d,H,'5',5) for H in ((1,1,1),(2,1,1),(1,2,1),(1,1,2))],flush=True)
    for k,al,H in (('BIK',4,(1,1,1)),('BIK',4,(2,1,1)),('BIK',4,(1,2,1)),('BIK',4,(1,1,2)),('BIK',4,(1,2,2)),('BIK',4,(2,1,2)),('BIK',4,(2,2,1)),('MAZ',10,(1,1,1)),('MAZ',10,(1,1,2)),('MAZ',10,(2,1,1)),('HEU',9,(1,1,1)),('HEU',9,(1,1,2)),('HEU',9,(2,1,1))):
        print(k,al,'Al',H,'anneaux a deux Al par maille >=',viol(k,al,H,8),flush=True)
