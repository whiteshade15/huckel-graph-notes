# theoremes B / conj 1-2 : structures choisies, haute precision (mpmath 50 chiffres)
from hp import *
import random,time
mp.dps=50;random.seed(5);t0=time.time();H={};bad=0;tot=0
def sp(n):
    k=random.randrange(3)
    if k==0: return [mpf(0)]+[mpf(random.gauss(0,1)*random.choice([3,20,60])) for _ in range(n)]
    if k==1: return [mpf(0) if i in(0,n) else mpf(-random.uniform(0,80)) for i in range(n+1)]
    s=random.uniform(1,15);return [mpf(-s*i*i+random.uniform(-1,1)*3) for i in range(n+1)]
while time.time()-t0<50:
    ns=random.choice([[1,1],[1,1,1],[2],[3],[1,2],[2,2],[1,3]]);w=random.random()<.6
    S=[]
    for n in ns:
        la=sp(n);sh=la[n]/n+random.gauss(0,8);S.append(([mpf(i) for i in range(n+1)],[a-i*sh for i,a in enumerate(la)],exp(mpf(random.gauss(0,8)))))
    A,B=(exp(mpf(-random.uniform(0,40))),exp(mpf(-random.uniform(0,40)))) if w else (0,0)
    g=[]
    for l,la,c in S:g+=grid(l,la,12)
    if w: g+=[mpf(k) for k in range(-70,71)]
    g.sort()
    f=lambda t:sum(c*cum(l,la,t)[1] for l,la,c in S)+(A*exp(t)-B*exp(-t) if w else 0)
    k=len(ch(f,g));N=sum(ns);b=2*N+1 if w else 2*N-1;tot+=1;H.setdefault((tuple(ns),w),{}).setdefault(k,0);H[(tuple(ns),w)][k]+=1
    if k>b: bad+=1;print("VIOL",ns,w,k,S,A,B)
print(tot,"viol",bad)
for k in sorted(H):print(k,dict(sorted(H[k].items())))
