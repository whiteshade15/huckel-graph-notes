# certificat local : amas de sites S ; poids aretes w_e>=? et sites w_v ; min sur coloriages = M ; borne par maille sur h+mu*P
from cl2 import *
from lp1 import ops,act,xyz
import time
from collections import Counter,defaultdict
tot={('i','i'):8,('i','k'):48,('k','k'):12,('c','k'):24}
im=lambda f,s,t: frozenset(act(f,s,c) for c in t)
TYP={t:typ(t) for t in T}
allF=set()
for c in cells:
    for d in near(c):
        F=frozenset(cells[c]&cells[d])
        if len(F) in(5,6): allF.add(F)
def closedpents(S): return [F for F in allF if F<=S]
def group(S):
    S=set(S); out=[]; cen=sum(np.mean([xyz(c) for c in t],axis=0) for t in S)/len(S)
    for f in ops:
        c2=sum(np.mean([f(xyz(c)) for c in t],axis=0) for t in S)/len(S); s=cen-c2; q=tuple(int(round(v)) for v in s)
        if max(abs(a-b) for a,b in zip(s,q))>1e-6 or any(v%4 for v in q): continue
        if {im(f,q,t) for t in S}==S: out.append((f,q))
    return out
def grow(S):  # ajoute les pentagones touchant S
    R=set(S)
    for F in allF:
        if F&set(S): R|=F
    return R
class Loc:
    def __init__(s,S,w=2):
        s.S=sorted(S,key=lambda t:sorted(t)); st=set(S); s.G=group(S); s.ed=sorted({tuple(sorted((t,u),key=lambda t:sorted(t))) for t in S for u in nb[t] if u in st},key=lambda e:[sorted(x) for x in e])
        s.cv={};k=0
        for t in s.S:
            if t in s.cv: continue
            for g in s.G: s.cv[im(*g,t)]=k
            k+=1
        s.kv=k; s.ce={}
        fe={frozenset(e) for e in s.ed}
        for e in s.ed:
            e=frozenset(e)
            if e in s.ce: continue
            for g in s.G: s.ce[frozenset(im(*g,t) for t in e)]=k
            k+=1
        s.K=k; m=s.m=cp_model.CpModel(); s.X={t:m.NewBoolVar('') for t in s.S}; s.Z={}
        for a,b in s.ed: z=m.NewBoolVar(''); s.Z[a,b]=z; x,y=s.X[a],s.X[b]; m.AddBoolOr([x,y,z]); m.AddBoolOr([x.Not(),y.Not(),z]); m.AddBoolOr([x,y.Not(),z.Not()]); m.AddBoolOr([x.Not(),y,z.Not()])
        for F in closedpents(st):
            if len(F)==5: m.Add(sum(s.Z[e] for e in s.ed if e[0] in F and e[1] in F)>=1)
        s.w=w; s.A=[]
        ks=list(size); te=list(tot); s.Eq=[[0]*(s.K+1) for _ in ks+te]
        for t in s.S: s.Eq[ks.index(TYP[t])][s.cv[t]]+=1
        for e in s.ed: s.Eq[3+te.index(tuple(sorted((TYP[e[0]],TYP[e[1]]))))][s.ce[frozenset(e)]]+=1
        s.ok=all(any(r) for r in s.Eq)
    def row(s,val):
        r=[0]*(s.K+1)
        for t in s.S: r[s.cv[t]]-=val[t]
        for a,b in s.ed: r[s.ce[frozenset((a,b))]]-=val[a]==val[b]
        r[s.K]=1; return r
    def solve(s,mu,T=60,tl=10,box=30,verb=True):
        beq=[mu*size[k] for k in size]+list(tot.values()); t0=time.time(); best=-1e9; it=0; seen=set(map(tuple,s.A))
        while time.time()-t0<T:
            r=linprog([0]*s.K+[-1],A_ub=s.A or None,b_ub=[0]*len(s.A) or None,A_eq=s.Eq,b_eq=beq,bounds=[(-box,box)]*s.kv+[(-box if 0 else 0,box)]*(s.K-s.kv)+[(None,200)],method='highs')
            if r.status: print('LP',r.message); return
            W=[int(round(1000*x)) for x in r.x[:s.K]]
            s.m.Minimize(sum(W[s.cv[t]]*s.X[t] for t in s.S)+sum(W[s.ce[frozenset(e)]]*s.Z[e] for e in s.ed))
            sol=cp_model.CpSolver(); sol.parameters.num_workers=s.w; sol.parameters.max_time_in_seconds=tl; pool=[]
            class CB(cp_model.CpSolverSolutionCallback):
                def on_solution_callback(self): pool.append({t:self.Value(s.X[t]) for t in s.S})
            sol.Solve(s.m,CB()); it+=1; lb=sol.BestObjectiveBound()/1000
            if lb>best: best=lb; s.W=W
            if sol.ObjectiveValue()/1000>=r.x[s.K]-0.01: break
            for p in pool:
                q=tuple(s.row(p))
                if q not in seen: seen.add(q); s.A.append(list(q))
        if verb: print(len(s.S),'aretes',len(s.ed),'sym',len(s.G),'K',s.K,'mu',mu,'LP',round(r.x[s.K],3),'prouve',round(best,3),'cible',20+19*mu,'it',it,round(time.time()-t0),flush=True)
        return best
def iiedge():
    for t in T:
        if TYP[t]=='i' and all(max(abs(v) for v in c[1])==0 or 1 for c in t):
            for u in nb[t]:
                if TYP[u]=='i' and sum(abs(v) for c in t|u for v in c[1])<=3: return {t,u}
if __name__=="__main__":
    e=iiedge(); S1=grow(e); print(len(S1),Counter(TYP[t] for t in S1))
    Tp=set(e)
    for F in allF:
        if e<=F: Tp|=F
    for S in (Tp,S1):
        L=Loc(S); print('types ok',L.ok)
        if L.ok:
            for mu in (0,1.0,1.5): L.solve(mu,T=25)
