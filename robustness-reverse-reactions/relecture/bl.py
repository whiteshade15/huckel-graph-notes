from fractions import Fraction as F
import random
random.seed(5); mx={}
def chg(s):
    s=[x for x in s if x]; return sum((a>0)!=(b>0) for a,b in zip(s,s[1:]))
tot=0; viol=0; att={}
for n in range(1,8):
  for tr in range(400):
    lam=list(range(n+1)) if tr%4==0 else sorted(random.sample(range(0,random.choice([n+2,2*n+2,60])),n+1))
    lam=[F(x) for x in lam]; a=[F(random.randint(1,99),random.randint(1,99)) for _ in lam]
    P={};W={}
    for i in range(n+1):
      for j in range(n+1):
        s=lam[i]+lam[j]; P[s]=P.get(s,0)+a[i]*a[j]
        if i<j: W[s]=W.get(s,0)+a[i]*a[j]*(lam[i]-lam[j])**2
    A=sorted(P); eps=F(1,10); d=F(1,1000)
    num={};den=dict(P)
    for m,w in W.items():
        num[m]=-2*w
        for t in (m-eps,m+eps): num[t]=w; assert t not in den; den[t]=d
    ex=sorted(den); r=[num.get(e,0)/den[e] for e in ex]; c=chg([y-x for x,y in zip(r,r[1:])])
    b=2*len(A)-3; tot+=1; viol+=c>b; att[(n,tr%4==0)]=max(att.get((n,tr%4==0),-9),c-b)
    if tr%4==0:
        assert len(A)==2*n+1
        # numerateur de C' : 2WP + t(W'P-2WP')
        p={lam[i]:a[i] for i in range(n+1)}; q0={};q1={}
        for k,w in W.items():
            for l,x in p.items(): q0[k+l]=q0.get(k+l,0)+2*w*x; q1[k+l]=q1.get(k+l,0)+w*x*(k-2*l)
        assert len(q0)==3*n-1
print(tot,'cas, violations',viol,'max(chgts-(2|A|-3))',att)
