# nombre minimal d'anneaux a 5 portant 2 Al, regle L, a composition donnee
from certify import *
def mn(f,al,H,tl=20):
    n,N,ty,T,A,L,Tk=charge(f); G=list(itertools.product(*[range(h) for h in H])); m=cp_model.CpModel(); X={(i,g):m.NewBoolVar('') for i in range(n) for g in G}; Y=[]
    for c,b in Tk:
        for g in G:
            e=sum(X[a,tuple(x%h for x,h in zip(add(t,g),H))] for a,t in c)
            if len(c)==5: y=m.NewBoolVar(''); Y.append(y); m.Add(e<=1+y)
            else: m.Add(e<=b)
    m.Add(sum(X.values())==al*len(G)); m.Minimize(sum(Y)); s=cp_model.CpSolver(); s.parameters.max_time_in_seconds=tl; st=s.Solve(m); return f,al,H,s.ObjectiveValue()/len(G),s.BestObjectiveBound()/len(G),s.StatusName(st)
for a in [('BIK',4,(1,1,1)),('BIK',4,(2,1,1)),('BIK',4,(1,2,2)),('MAZ',10,(1,1,1)),('MAZ',10,(1,1,2)),('HEU',9,(1,1,1)),('HEU',9,(1,1,2)),('HEU',9,(2,1,1))]: print(*mn(*a),flush=True)
