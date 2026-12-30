# Cages a axe d'ordre 5 (enroulement a 5 bras, poles pentagones), puis bascule de 1 ou 2 liaisons d'une orbite de 5 :
# cherche F_e ~ F par un iso d'ordre 10. Prediction (preuve du rapport) : seulement n = 30(k+1)^2-10, et F a toujours une symetrie.
import sys,itertools; sys.dont_write_bytecode=True; sys.path.insert(0,'../scripts')
from recherche import embed,ipr,flips,flip,isos,order
def wind5(degs):
    E=set(); N=len(degs); rem=list(degs); K=5
    def add(p,sp,q,sq):
        for k in range(K):
            a,b=(p,(sp+k)%K),(q,(sq+k)%K)
            if a==b or frozenset((a,b)) in E: return False
            E.add(frozenset((a,b)))
        return True
    for k in range(K): E.add(frozenset((('P',0),(0,k))))
    add(0,0,0,1); rem[0]-=3; dq=[(0,0)]; i=1
    while i<N:
        def con(q,s):
            if rem[q]<=0: return False
            rem[q]-=1; rem[i]-=1; return add(i,0,q,s)
        if not con(*dq[-1]) or not con(dq[0][0],dq[0][1]+1): return None
        while dq and rem[dq[0][0]]==0:
            dq.pop(0)
            if not dq: break
            if not con(dq[0][0],dq[0][1]+1): return None
        while dq and rem[dq[-1][0]]==0:
            dq.pop()
            if not dq: break
            if not con(*dq[-1]): return None
        if rem[i]<0: return None
        dq.append((i,0)); i+=1
        if len(dq)==1:
            if not add(i-1,0,i-1,1): return None
            rem[i-1]-=2
            if rem[i-1]<0: return None
    if len(dq)!=1 or rem[dq[0][0]]!=1: return None
    for k in range(K): E.add(frozenset((('Q',0),(dq[0][0],k))))
    return E
lo,hi=int(sys.argv[1]),int(sys.argv[2])
for N in range(lo,hi+1):
    n=2*(5*N+2)-4; nK=0; res={}
    for P in itertools.combinations(range(N),2):
        d=[6]*N
        for p in P: d[p]=5
        E=wind5(d); K=embed(E) if E else None
        if not K: continue
        nK+=1
        rot=[m for s,m in isos(K,K) if s==1 and order(m)==5]
        fl=list(flips(K))
        for f in fl:
            orb=[f]; m=rot[0]
            for _ in range(4): orb.append(tuple(m[x] for x in orb[-1]))
            for sub in ((0,),(0,1),(0,2)):
                F=K; ok=True
                for j in sub:
                    A,B,C,D=orb[j]
                    if B not in F[A] or len(F[A])!=6 or len(F[B])!=6 or len(F[C])!=5 or len(F[D])!=5: ok=False; break
                    F=flip(F,A,B,C,D)
                if not ok: continue
                for g in flips(F):
                    for s,m2 in isos(flip(F,*g),F):
                        if order(m2)>2:
                            k=(s,order(m2),'IPR' if ipr(F) else 'non IPR','|Aut|=%d'%sum(1 for _ in isos(F,F))); res[k]=res.get(k,0)+1
    print('n',n,'cages C5',nK,res,flush=True)
