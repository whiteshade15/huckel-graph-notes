"""Une seule maille repetee (46 sites) : minimum exact de h pour CHAQUE nombre P d'atomes Pn, par elimination de variables
(programmation dynamique exhaustive, entiers, sans solveur). Dependance : numpy."""
import os,sys,itertools,numpy as np
sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from reseau import N
from collections import Counter
M=Counter(tuple(sorted((i,j))) for i in range(46) for j,_ in N[i]); M={e:c//2 for e,c in M.items()}
assert sum(M.values())==92 and all(a!=b for a,b in M)
adj=[set() for _ in range(46)]
for a,b in M: adj[a].add(b); adj[b].add(a)
import random
def ordre(seed):
    r=random.Random(seed); A=[set(x) for x in adj]; left=set(range(46)); o=[]; w=0
    while left:
        v=min(left,key=lambda v:(sum(1 for x in A[v] for y in A[v] if x<y and y not in A[x]),len(A[v]),r.random()))
        w=max(w,len(A[v])); o.append((v,sorted(A[v])))
        for x in A[v]: A[x]|=A[v]-{x}; A[x].discard(v)
        left.discard(v)
    return w,sum(2**len(n) for _,n in o),o
w,c,o=min((ordre(s) for s in range(300)),key=lambda t:t[:2]); print("largeur",w,"etats",c,flush=True)
INF=10**4; pos={v:k for k,(v,_) in enumerate(o)}; F=[[] for _ in range(46)]
for (a,b),m in M.items(): F[min(pos[a],pos[b])].append(((a,b),np.array([[m,0],[0,m]],dtype=np.int16)[None]))
fin=None
def mp(A,B):   # convolution (min,+) sur le nombre d'atomes Pn (axe 0)
    R=np.full((A.shape[0]+B.shape[0]-1,)+np.broadcast_shapes(A.shape[1:],B.shape[1:]),INF,dtype=np.int16)
    for i in range(A.shape[0]):
        for j in range(B.shape[0]): np.minimum(R[i+j:i+j+1],A[i:i+1]+B[j:j+1],out=R[i+j:i+j+1])
    return R
res=np.zeros((1,),dtype=np.int16)
for k,(v,nb) in enumerate(o):
    vs=[v]+nb; ax={x:i for i,x in enumerate(vs)}; T=np.full((2,)+(2,)*len(vs),INF,dtype=np.int16); T[0,0]=0; T[1,1]=0
    for fv,ft in sorted(F[k],key=lambda f:f[1].shape[0]):
        pe=sorted(range(len(fv)),key=lambda i:ax[fv[i]]); sh=[1]*len(vs)
        for i in pe: sh[ax[fv[i]]]=2
        T=mp(T,np.transpose(ft,[0]+[i+1 for i in pe]).reshape([ft.shape[0]]+sh))
    F[k]=None; T=T.min(axis=1)
    if nb: F[min(pos[x] for x in nb)].append((tuple(nb),T))
    else: res=mp(res,T)
print("P : minimum de h sur une maille"); print({P:int(x) for P,x in enumerate(res)})
print("P = 19 : h =",int(res[19]),", Pn-Pn =",(int(res[19])-16)//2,"; composition libre :",int(res.min()))
assert res[19]==22 and res.min()==20
