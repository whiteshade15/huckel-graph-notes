import sys
from constr_lib import *
from collections import Counter
sys.setrecursionlimit(10000)
NR=28
st=Counter()
def comps_vertex(S,R):
    # composantes du complementaire ferme (contact par sommet) ; renvoie triangles des poches
    xs=[t[0] for t in S];ys=[t[1] for t in S];x0,x1,y0,y1=min(xs)-2,max(xs)+2,min(ys)-2,max(ys)+2
    allt={(x,y,d) for x in range(x0,x1+1) for y in range(y0,y1+1) for d in(0,1)}-S
    seen={(x0,y0,0)};q=[(x0,y0,0)]
    while q:
        t=q.pop()
        for v in verts(t):
            for u in tri(v):
                if u in allt and u not in seen:seen.add(u);q.append(u)
    return allt-seen
def inside(c):
    # hexagones interieurs : parcours depuis l'exterieur via aretes du reseau triangulaire non coupees par C
    links={frozenset((c[i],c[i-1])) for i in range(len(c))}
    P={v for t in c for v in verts(t)}
    x0=min(v[0] for v in P)-1;x1=max(v[0] for v in P)+1;y0=min(v[1] for v in P)-1;y1=max(v[1] for v in P)+1
    seen={(x0,y0)};q=[(x0,y0)]
    while q:
        a=q.pop()
        for i in range(6):
            b=add(a,D[i])
            if not(x0<=b[0]<=x1 and y0<=b[1]<=y1) or b in seen:continue
            tt=[t for t in tri(a) if b in verts(t)]
            if frozenset(tt) in links:continue
            seen.add(b);q.append(b)
    return {(x,y) for x in range(x0,x1+1) for y in range(y0,y1+1)}-seen
def check(c):
    n=len(c);S=set(c);b=per(S);A=inside(c);h=len(A)
    St={t for a in A for t in tri(a)};I=St-S;i=len(I)
    assert S<=St and n==4*h+2-2*i
    J=comps_vertex(S,None)-I;j=len(J)
    for t in I:
        assert all(q in S or q in I for q in nb(t)) and all(v in A for v in verts(t))
    R=S|I|J
    assert b==per(R)+per(I)+per(J)
    assert not comps_vertex(R,None)
    if i:assert per(I)>=p(i)
    if j:assert per(J)>=p(j)>=3
    assert contacts(c,True)==(n-b)//2
    e=sum(add(a,d) in A for a in A for d in D)//2
    q=[next(iter(A))];s={q[0]}
    while q:
        a=q.pop()
        for d in D:
            u=add(a,d)
            if u in A and u not in s:s.add(u);q.append(u)
    assert len(s)==h
    assert (e==h-1)==(i==0)
    st[(n,'i>0' if i else 'i=0','j>0' if j else 'j=0')]+=1
def go(c,o,s0):
    t=c[-1]
    for q in nb(t):
        if q==s0 and len(c)>=6 and c[1]<c[-1]:check(c)
        if len(c)<NR and q>s0 and q not in o and abs(q[0]-s0[0])+abs(q[1]-s0[1])<=NR-len(c):
            c.append(q);o.add(q);go(c,o,s0);c.pop();o.discard(q)
for d in(0,1):go([(0,0,d)],{(0,0,d)},(0,0,d))
for k in sorted(st):print(k,st[k])
