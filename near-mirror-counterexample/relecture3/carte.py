"""Cartes triangulees simples : rotation depuis les triangles, codes canoniques, automorphismes."""
def rotation(tris):
    nx={}
    for (a,b,c) in tris:
        for x,y,z in((a,b,c),(b,c,a),(c,a,b)):
            assert (x,y) not in nx, "brin double"
            nx[(x,y)]=z          # autour de x, z suit y
    rot={}
    for (x,y) in nx: rot.setdefault(x,y)
    R={}
    for x,y0 in rot.items():
        L=[y0]
        while True:
            y=nx[(x,L[-1])]
            if y==y0: break
            L.append(y); assert len(L)<99
        R[x]=L
    assert sum(map(len,R.values()))==len(nx)
    return R
def code(R,x,y,sg):
    num={x:0,y:1}; first={x:y,y:x}; Q=[x,y]; out=[]; i=0
    while i<len(Q):
        v=Q[i]; L=R[v]; d=len(L); k=L.index(first[v]); row=[]
        for t in range(d):
            u=L[(k+sg*t)%d]
            if u not in num: num[u]=len(Q); first[u]=v; Q.append(u)
            row.append(num[u])
        out.append(tuple(row)); i+=1
    return tuple(out),Q
def codes(R):
    return [(code(R,x,y,s),s) for x in R for y in R[x] for s in(1,-1)]
def canon(R):
    m=min(len(L) for L in R.values())
    best=None; auts=[]
    for x in R:
        if len(R[x])!=m: continue
        for y in R[x]:
            for s in(1,-1):
                c,Q=code(R,x,y,s)
                if best is None or c<best: best=c; auts=[(s,Q)]
                elif c==best: auts.append((s,Q))
    return best,auts
