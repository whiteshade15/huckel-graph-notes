from sup import *; import time
def cluster(n,T,A,ctr,rad):
    V=[]
    for g in itertools.product(range(-3,4),repeat=3):
        for i in range(n):
            d=np.linalg.norm((T[i]+g-ctr)@A)
            if d<rad+1e-3: V.append((round(d,2),(i,g)))
    return [v for _,v in sorted(V)]
def bound(n,ty,V,cons,tl=100,goal=None,verb=0):
    ix={v:k for k,v in enumerate(V)}; m=len(V); C=set()
    for c,b in cons:
        for i in range(-3,4):
          for j in range(-3,4):
            for k in range(-3,4):
                w=[ix[x] for x in ((a,add(t,(i,j,k))) for a,t in c) if x in ix]
                if len(w)>b: C.add((tuple(sorted(w)),b))
    C=[c for c in C if not any(c is not d and d[1]<=c[1] and set(c[0])<=set(d[0]) and c!=d for d in C)] if len(C)<1500 else list(C)
    tp=sorted(set(ty)); orb=Counter(ty)
    if any(not any(ty[v[0]]==t for v in V) for t in tp): return None
    Aeq=np.zeros((len(tp),m+1)); 
    for k,v in enumerate(V): Aeq[tp.index(ty[v[0]]),k]=1
    beq=[orb[t] for t in tp]
    md=cp_model.CpModel(); X=[md.NewBoolVar('') for _ in V]
    for w,b in C: md.Add(sum(X[k] for k in w)<=b)
    rows=[];t0=time.time(); best=(1e9,None); S=10**5
    a=np.array([orb[ty[v[0]]]/sum(ty[u[0]]==ty[v[0]] for u in V) for v in V]); it=0; lo=0
    while time.time()-t0<tl:
        it+=1; q=np.round(a*S).astype(int); md.Maximize(sum(int(c)*x for c,x in zip(q,X))); s=cp_model.CpSolver(); s.parameters.num_workers=1; s.parameters.max_time_in_seconds=20
        sols=[]
        class CB(cp_model.CpSolverSolutionCallback):
            def on_solution_callback(self): sols.append([self.Value(x) for x in X])
        st=s.Solve(md,CB()); ub=s.BestObjectiveBound()/S
        if ub<best[0]: best=(ub,a.copy())
        for r in sols[-6:]: rows.append(r+[-1])
        r=linprog([0]*m+[1],A_ub=np.array(rows),b_ub=[0]*len(rows),A_eq=Aeq,b_eq=beq,bounds=[(0,None)]*(m+1),method='highs-ipm' if it%2 else 'highs'); lo=r.fun
        if best[0]-lo<1e-4*lo or (goal and lo>goal+.3 and it>30 and False): break
        a=.35*r.x[:m]+.65*best[1] if it%3 else r.x[:m]
    return best[0],lo,it,m,best[1]
if __name__=="__main__":
    f,kind,rad,tl=sys.argv[1],sys.argv[2],float(sys.argv[3]),float(sys.argv[4]); n,N,ty,T,A,L,Tk=load(f); from auto import orbits; ty=orbits(n,N)[1]; goal=float(sys.argv[5]); nb=0; cons=L if kind=='L' else Tk
    P=[tuple(Fr(x,4) for x in g) for g in itertools.product(range(4),repeat=3)]; seen=set()
    for p in P:
        V=cluster(n,T,A,np.array([float(x) for x in p]),rad); sig=(len(V),tuple(sorted(Counter(ty[v[0]] for v in V).items())))
        if sig in seen: continue
        seen.add(sig); r=bound(n,ty,V,cons,tl); print(f,kind,[str(x) for x in p],len(V),r and [round(float(x),4) for x in r[:3]],flush=True)
        if r and r[0]<goal+2e-3:
            import json; json.dump([f,kind,rad,[[v[0],list(v[1])] for v in V],[float(x) for x in r[4]],r[0]],open("w_%s_%s.json"%(f,kind),"w")); print("ATTEINT"); break
