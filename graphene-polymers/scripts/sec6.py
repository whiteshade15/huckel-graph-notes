from math import isqrt
D=[(1,0),(1,-1),(0,-1),(-1,0),(-1,1),(0,1)]
A=[(0,0)];x=y=0;S=set();corn=set();info=[None];n=1
def tri(p,a,b): return frozenset([p,(p[0]+a[0],p[1]+a[1]),(p[0]+b[0],p[1]+b[1])])
def T(p): return [tri(p,D[i],D[(i+1)%6]) for i in range(6)]
S.update(T((0,0)));occ={(0,0)};bad=0
for s in range(1,150):
    d=(s-1)%6;L=(s+2)//3
    for k in range(L):
        x+=D[d][0];y+=D[d][1];p=(x,y);cor=k==L-1
        if sum((x+a,y+b) in occ for a,b in D)!=1: bad+=1
        new=[t for t in T(p) if t not in S]
        c=0
        for t in new:
            u,v=[w for w in t if w!=p]; r=(u[0]+v[0]-x,u[1]+v[1]-y); c+= frozenset([u,v,r]) in S
        if len(new)!=4 or c!=(0 if cor else 1): bad+=1
        if s>=7 and not cor:   # (x+1,-2) dans le repere local = p + D0 + 2 D2
            r=(x+D[d][0]+2*D[(d+2)%6][0],y+D[d][1]+2*D[(d+2)%6][1])
            if r not in occ: bad+=1
        S.update(new);occ.add(p);n+=1
    q=s+2
    if n!=q*(q-1)//6+1: bad+=1
print("points",n,"echecs",bad)
