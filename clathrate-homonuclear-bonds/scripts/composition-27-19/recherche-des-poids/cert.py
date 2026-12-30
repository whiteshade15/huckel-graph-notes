# certificat rationnel : M fixe, norme L1 minimale, puis arrondi exact
from loc3 import *
from fractions import Fraction as Fr
import json
def cert(L,mu,M,T=60,sc=720720,den=5040):
    mu=float(mu);beq=[mu*size[k] for k in size]+list(tot.values()); K=L.K; L.go(mu,T=T); t0=time.time()
    seen=set(L.A)
    n=[L.vc.count(c) for c in range(K)]; m=[L.cls.count(c) for c in range(K)]; mult=np.array([a+b for a,b in zip(n,m)])
    while time.time()-t0<T:
        A=np.array(L.A)[:,:K]
        Aub=np.vstack([np.hstack([A,np.zeros((len(A),K))]),np.hstack([np.eye(K),-np.eye(K)]),np.hstack([-np.eye(K),-np.eye(K)])]); bub=[-M]*len(A)+[0]*(2*K)
        r=linprog(list(np.zeros(K))+list(mult*(1+1e-3*np.arange(K))),A_ub=Aub,b_ub=bub,A_eq=np.hstack([np.array(L.Eq,float)[:,:K],np.zeros((7,K))]),b_eq=beq,bounds=[(None,None)]*K+[(0,None)]*K,method='highs-ds')
        if r.status: print('infaisable',r.message); return None
        w=r.x[:K]; W=np.round(w*sc).astype(int); mm,sols=L.E.solve([W[c] for c in L.vc],[W[c] for c in L.cls],20,L.rng)
        new=[y for y in L.rows(sols) if y not in seen]
        if mm/sc>=M-1e-4:
            q=[Fr(x).limit_denominator(den) for x in w]; D=np.lcm.reduce([x.denominator for x in q]); W=[int(x*int(D)) for x in q]
            mm,_=L.E.solve([W[c] for c in L.vc],[W[c] for c in L.cls],1)
            eq=[sum(Fr(int(a))*b for a,b in zip(row[:K],q))==Fr(b2).limit_denominator(1000) for row,b2 in zip(L.Eq,beq)]
            print('exact ? D',D,'min',Fr(mm,int(D)),'sommes',eq,'nonnuls',sum(x!=0 for x in q),flush=True)
            if all(eq) and Fr(mm,int(D))>=Fr(M).limit_denominator(1000): return q,int(D)
            return None
        for y in new: seen.add(y);L.A.append(y)
        if not new: print('bloque',mm/sc); return None
def save(L,q,D,mu,M,fn):
    from itertools import chain
    json.dump({"mu":str(mu),"M":str(M),"D":D,"sites":[[list(map(float,ctr(t))),TYP[t],int(q[L.cv[t]]*D)] for t in L.S],"aretes":[[L.S.index(a),L.S.index(b),int(q[L.ce[frozenset((a,b))]]*D)] for a,b in L.ed]},open(fn,'w'))
def ctr(t): return np.mean([np.array(xyz(c))/4 for c in t],axis=0)
if __name__=="__main__":
    L=L3(C['T1']).prep(); r=cert(L,1.25,43.75)
    if r:
        q,D=r; save(L,q,D,Fr(5,4),Fr(175,4),'./cert_125.json')
        print([(k,sorted({TYP[t] for t in L.S if L.cv[t]==k}) or sorted({TYP[a]+TYP[b] for a,b in L.ed if L.ce[frozenset((a,b))]==k}),str(q[k])) for k in range(L.K) if q[k]!=0])
