from loc2 import *
from dp import Elim
class L3(Loc):
    def prep(s):
        ix={t:i for i,t in enumerate(s.S)}; s.E=Elim(len(s.S),[(ix[a],ix[b]) for a,b in s.ed]); s.cls=[s.ce[frozenset(e)] for e in s.ed]; s.vc=[s.cv[t] for t in s.S]; s.rng=np.random.default_rng(1)
        s.EI=np.array(s.E.edges); return s
    def rows(s,sols):
        X=np.array(sols); o=[]
        same=(X[:,s.EI[:,0]]==X[:,s.EI[:,1]])
        for k in range(len(X)):
            r=np.zeros(s.K+1); np.subtract.at(r,s.vc,X[k]); np.subtract.at(r,s.cls,same[k].astype(float)); r[s.K]=1; o.append(tuple(r))
        return o
    def go(s,mu,T=60,box=40,sc=20000,back=12,verb=True,tol=0.003):
        beq=[mu*size[k] for k in size]+list(tot.values()); t0=time.time(); best=-1e9; it=0; seen=set(s.A)
        cen=None
        while time.time()-t0<T:
            r=linprog([0]*s.K+[-1],A_ub=np.array(s.A) if s.A else None,b_ub=[0]*len(s.A) if s.A else None,A_eq=s.Eq,b_eq=beq,bounds=[(-box,box)]*s.K+[(None,300)],method='highs')
            w=r.x[:s.K]; ub=r.x[s.K]
            cand=[w] if cen is None else [0.3*w+0.7*cen, w]
            for q in cand:
                W=np.round(q*sc).astype(int); m,sols=s.E.solve([W[c] for c in s.vc],[W[c] for c in s.cls],back,s.rng); m/=sc
                if m>best: best=m; s.W=W; cen=q
                for y in s.rows(sols):
                    if y not in seen: seen.add(y); s.A.append(y)
            it+=1
            if ub-best<tol: break
        if verb: print(len(s.S),'ar',len(s.ed),'sym',len(s.G),'K',s.K,'larg',s.E.width,'mu',mu,'LP',round(ub,3),'prouve',round(best,3),'cible',20+19*mu,'=> h(19)>=',round(best-19*mu,3),'it',it,round(time.time()-t0),flush=True)
        return best
if __name__=="__main__":
    for n in sys.argv[2].split(','):
        L=L3(C[n]); 
        if not L.ok: print(n,'types manquants'); continue
        L.prep()
        for mu in eval(sys.argv[1]): print(n,end=' '); L.go(mu,T=float(sys.argv[3]))
