from math import isqrt
D=[(1,0),(0,1),(-1,1),(-1,0),(0,-1),(1,-1)]
def add(a,b):return(a[0]+b[0],a[1]+b[1])
def tri(p):
    x,y=p;return [(x,y,0),(x-1,y,0),(x,y-1,0),(x-1,y,1),(x,y-1,1),(x-1,y-1,1)]
def nb(t):
    x,y,d=t;return [(x,y,0),(x+1,y,0),(x,y+1,0)] if d else [(x,y,1),(x-1,y,1),(x,y-1,1)]
def verts(t):
    x,y,d=t;return [(x+1,y),(x,y+1),(x+1,y+1)] if d else [(x,y),(x+1,y),(x,y+1)]
def per(S):return sum(q not in S for t in S for q in nb(t))
def p(N):
    r=0
    while r*r<6*N or (r-N)%2:r+=1
    return r
def ring(H):
    """bord de la reunion d'hexagones H : cycle de sites, ou None"""
    adj={}
    for a in H:
        for i in range(6):
            if add(a,D[i]) in H:continue
            # cote du nid d'abeilles entre les triangles (a,Di,Di-1) et (a,Di,Di+1)
            def T(u,v,w):
                x=min(u[0],v[0],w[0]);y=min(u[1],v[1],w[1]);
                return (x,y,0) if (x,y) in(u,v,w) else (x,y,1)
            b=add(a,D[i]);t1=T(a,b,add(a,D[i-1]));t2=T(a,b,add(a,D[(i+1)%6]))
            assert t2 in nb(t1)
            adj.setdefault(t1,[]).append(t2);adj.setdefault(t2,[]).append(t1)
    if any(len(v)!=2 for v in adj.values()):return None
    s=next(iter(adj));c=[s];pr=None;cur=s
    while 1:
        n=[q for q in adj[cur] if q!=pr];q=n[0]
        if q==s:break
        c.append(q);pr,cur=cur,q
    return c if len(c)==len(adj) else None
def contacts(c,cyc):
    ix={t:i for i,t in enumerate(c)};n=len(c);assert len(ix)==n
    k=0
    for t in c:
        for q in nb(t):
            if q in ix:
                d=abs(ix[t]-ix[q])
                if d!=1 and not(cyc and d==n-1):k+=1
    for i in range(n-1):assert c[i+1] in nb(c[i])
    if cyc:assert c[0] in nb(c[-1])
    return k//2
