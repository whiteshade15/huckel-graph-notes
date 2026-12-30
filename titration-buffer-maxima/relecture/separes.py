from ex import *
import itertools
# sites tres separes : bornes kN-1 et 2N+1 pour toute composition
def parts(n,m=None):
    m=m or n
    if n==0:yield ();return
    for i in range(min(n,m),0,-1):
        for r in parts(n-i,i):yield (i,)+r
W=10**4
for N in range(1,7):
    for comp in parts(N):
        out=[];pk=list(range(N));
        # repartition entrelacee des pK
        idx=[[] for _ in comp];q=0;L=list(range(N))
        import random;random.seed(N);random.shuffle(L)
        for j,n in enumerate(comp):idx[j]=sorted(L[q:q+n]);q+=n
        M=W**(N)
        def mk(sign):
            sp=[]
            for S in idx:
                # a_i = prod K, K=W^-pk ; mis a l'echelle
                e=[0]
                for s in S:e.append(e[-1]-s*3)
                m=-min(e);a=[W**(x+m) for x in e];f=[0]
                for s in S:f.append(f[-1]+(sign**s))
                sp.append((a,f))
            return sp
        KM=4 if N<=4 else 3
        res=[]
        for k in range(1,KM+1):
            sp=mk(-1 if k%2 else 1);Q,P=build(sp);R=ders(Q,P,k);res.append((changes(R[k]),k*N-1))
        sp=mk(1);Q,P=build(sp);R=ders(Q,P,2);
        # eau : A=eps, B grand : on decale : A x + B/x avec A=W^-(3N+3), B=W^-3
        den=W**(3*N+3);w=water([den*c for c in R[2]],P,1,W**(3*N))
        res.append((changes(w),2*N+1))
        print(N,comp,res,'OK' if all(a==b for a,b in res) else 'NON ATTEINT',flush=True)
