from z import *; from scipy.optimize import linprog; from ortools.sat.python import cp_model
from collections import Counter
def lp(n,cons):
    r=linprog([-1]*n,A_ub=np.array([[Counter(a for a,_ in c)[i] for i in range(n)] for c,_ in cons]),b_ub=[b for _,b in cons],bounds=(0,1),method='highs'); return -r.fun
def ip(n,cons,H,tl=10):
    G=list(itertools.product(*[range(h) for h in H])); m=cp_model.CpModel(); X={(i,g):m.NewBoolVar('') for i in range(n) for g in G}
    for c,b in cons:
        for g in G: m.Add(sum(X[a,tuple(x%h for x,h in zip(add(t,g),H))] for a,t in c)<=b)
    m.Maximize(sum(X.values())); s=cp_model.CpSolver(); s.parameters.max_time_in_seconds=tl; s.parameters.num_workers=4; st=s.Solve(m); return s.ObjectiveValue()/len(G),s.BestObjectiveBound()/len(G),s.StatusName(st)
if __name__=="__main__":
    D='/root/zeo/x/RASPA2-2.0.4/structures/zeolites/cif/'; seen={}
    for f in sorted(os.listdir(D)):
        try: n,N,ty,T,A=net(D+f)
        except Exception as e: print(f,'ERR',str(e)[:80]); continue
        if n>200: print(f,n,'grand'); continue
        R=rings(n,N,5); C=Counter(map(len,R)); E=[((i,(0,0,0)),(j,t)) for i in range(n) for j,t in N[i] if (i,(0,0,0))<(j,t)]
        if not (C[5] or C[3]): print(f,n,dict(C)); continue
        L=[(e,1) for e in E]+[(r,len(r)//2) for r in R if len(r)%2]; Tk=[(e,1) for e in E]+[(r,1 if len(r)==5 else len(r)//2) for r in R if len(r)%2]
        print(f,n,dict(C),'L: lp %.4f ip %.4f %.4f %s'%((lp(n,L),)+ip(n,L,(1,1,1))),'| T: lp %.4f ip %.4f %.4f %s'%((lp(n,Tk),)+ip(n,Tk,(1,1,1))),flush=True)
