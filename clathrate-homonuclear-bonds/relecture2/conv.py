"""Sens direct teste par calcul : h=17n sans les 3 conditions ? recuit + SAT/CP-SAT."""
import random,time,math
from egal import *
from ortools.sat.python import cp_model
S2=Super([[2,0,0],[0,2,0],[0,0,2]]); hv,cl=base(S2); s=Solver('cadical153',bootstrap_with=cl+cond(S2,hv)); print('2x2x2, 3 conditions :','SAT' if s.solve() else 'UNSAT')
S=Super([[1,0,1],[0,1,1],[0,0,4]]); N=[[] for _ in range(S.N)]
for a,b in S.edges: N[a].append(b);N[b].append(a)
r=random.Random(5); t=time.time(); found=set(); hist=Counter(); 
while time.time()-t<45:
    x=[r.randrange(2) for _ in range(S.N)]; K=600
    for k in range(K):
        T=1.0*(.12)**(k/K)
        for _ in range(S.N):
            i=r.randrange(S.N); d=sum(-1 if x[i]==x[j] else 1 for j in N[i])
            if d<=0 or r.random()<math.exp(-d/T): x[i]^=1
    h,P,c=analyse(S,x); assert (h==68)==all(c); hist[h]+=1
    if h==68: found.add(tuple(x))
print('recuits',dict(sorted(hist.items())),'arrangements a 68 distincts',len(found))
m=cp_model.CpModel(); x=[m.NewBoolVar('') for _ in range(S.N)]; H=[m.NewBoolVar('') for _ in S.edges]
for (a,b),h in zip(S.edges,H): m.AddBoolXOr([x[a],x[b],h])
for p in S.pent: m.Add(sum(H[e] for e in p)==1+2*m.NewIntVar(0,2,''))
m.Add(sum(H)<=68); viol=[h for h,ty in zip(H,S.etype) if ty=='kk']
for p in S.pent: v=m.NewBoolVar(''); m.Add(sum(H[e] for e in p)>=3).OnlyEnforceIf(v); viol.append(v)
ik={}
for h,ty,(a,b) in zip(H,S.etype,S.edges):
    if ty=='ik': ik.setdefault(a if TY[a%46]=='i' else b,[]).append(h)
for h,ty,(a,b) in zip(H,S.etype,S.edges):
    if ty=='ii':
        for q in(a,b):
            for lo in (0,1):
                v=m.NewBoolVar(''); m.AddImplication(v,h.Not()); (m.Add(sum(ik[q])==0) if lo==0 else m.Add(sum(ik[q])>=2)).OnlyEnforceIf(v); viol.append(v)
m.AddBoolOr(viol); s=cp_model.CpSolver(); s.parameters.max_time_in_seconds=55; s.parameters.num_workers=4
print('h<=68 et conditions violees :',s.StatusName(s.Solve(m)),round(s.WallTime(),1),'s')
