from math import gcd
def H(w,s):
    S=[(a,b) for a in range(s+1) for b in range(s+1-a) if a+b>=2 and (w*a+b)%2==0 and w*a+b>=2*(a+b-1) and 2*max(w*(a>0),b>0)<=w*a+b]
    P=list(dict.fromkeys(S)); best=1
    # rank 1 pairs and rank 2 triples
    from itertools import combinations
    for x,y in combinations(P,2):
        d=x[0]*y[1]-x[1]*y[0]
        if d==0:
            g=gcd(*x,*y); best=max(best,gcd(*x)//gcd(gcd(*x),gcd(*y)),gcd(*y)//gcd(gcd(*x),gcd(*y))); continue
        d=abs(d)
        # coefficient of v = order of v modulo <x,y>
        if d<=best: continue
        for v in P:
            p=v[0]*y[1]-v[1]*y[0]; q=x[0]*v[1]-x[1]*v[0]
            best=max(best,d//gcd(d,p,q))
    return best
f={2:lambda s:s,3:lambda s:(s//2)*(s//2+1),4:lambda s:s*((s+1)//3)}
for w,s0 in ((2,3),(3,4),(4,3)):
    r=[(H(w,s),f[w](s)) for s in range(s0,46)]
    print(w,all(a==b for a,b in r),r[:8])
print("s=3 N/H",H(3,3))
for w in (5,6,7,8): print(w,[H(w,s) for s in range(3,20)])
