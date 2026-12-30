import sys
from math import isqrt
def h(m):
    s=isqrt(4*m); return s if s*s==4*m else s+1
def box(n):
    best=(0,None)
    a=1
    while a**3<=n:
        for t in ((a,a,a),(a,a,a+1),(a,a+1,a+1)):
            v=t[0]*t[1]*t[2]
            if v<=n and v>best[0]: best=(v,t)
        a+=1
    return best
def sigma(n):
    B,(x,y,z)=box(n); return x*y+y*z+x*z+h(n-B)
class Ring:
    def __init__(s,cyc):
        m=len(cyc); s.nx={cyc[i]:cyc[(i+1)%m] for i in range(m)}; s.pv={v:u for u,v in s.nx.items()}
        assert len(s.nx)==m
    def edge(s,u,v): return s.nx.get(u)==v or s.nx.get(v)==u
    def domino(s,u,v,d):
        assert s.edge(u,v),("arete absente",u,v)
        if s.nx[u]!=v: u,v=v,u
        u2=tuple(a+b for a,b in zip(u,d)); v2=tuple(a+b for a,b in zip(v,d))
        assert u2 not in s.nx and v2 not in s.nx,("site occupe",u2,v2)
        s.nx[u]=u2;s.nx[u2]=v2;s.nx[v2]=v;s.pv[v]=v2;s.pv[v2]=u2;s.pv[u2]=u
def rect(A,c):  # cycle (x,z), ligne du haut z=c-1 entiere, commence en (0,top)->(1,top)
    assert A>=2 and c>=2 and A*c%2==0
    p=[(x,c-1) for x in range(A)]
    if c%2==0:
        for k,z in enumerate(range(c-2,-1,-1)): p+=[(x,z) for x in (range(A-1,0,-1) if k%2==0 else range(1,A))]
        # c-1 lignes, nombre impair : finit en x=1,z=0
        p+=[(0,z) for z in range(0,c-1)]
    else:
        for k,x in enumerate(range(A-1,-1,-1)): p+=[(x,z) for z in (range(c-2,-1,-1) if k%2==0 else range(0,c-1))]
    ok(p); assert set(p)=={(x,z) for x in range(A) for z in range(c)}
    return p
def ok(p):
    m=len(p); assert len(set(p))==m
    for i in range(m): assert sum(abs(a-b) for a,b in zip(p[i],p[(i+1)%m]))==1,(p[i],p[(i+1)%m])
def fingers(C,par,depth): # M1 = aretes (C[i],C[i+1]) i=par mod 2
    m=len(C); out=[]; assert m%2==0
    for i in range(par,m+par,2):
        u,v=C[i%m],C[(i+1)%m]; d=depth(u); assert d==depth(v)
        out+=[(u[0],y,u[1]) for y in range(d)]+[(v[0],y,v[1]) for y in range(d-1,-1,-1)]
    return Ring(out)
stats={}
def layer(R,A,b,m,z,dz,mirror=False):
    X=(lambda x:A-1-x) if mirror else (lambda x:x)
    s=h(m); assert m%2==0 and 2<=m<=A*b
    ws=[w for w in range(2,A+1,2) if 1<=s-w<=b and w*(s-w)>=m]
    # regle du texte 4.1
    t=s//2
    if s%2: w=t if t%2==0 else t+1
    else: w=t if t%2==0 else t+1
    def dom(x,y):
        if y==0: R.domino((X(x),0,z),(X(x+1),0,z),(0,0,dz))
        else: R.domino((X(x),y-1,z+dz),(X(x+1),y-1,z+dz),(0,1,0))
    if ws:
        assert w in ws,("w du texte hors (alpha)",A,b,m,w,ws)
        k=w//2; q,r=divmod(m//2,k)
        for i in range(k):
            for y in range(q+(i<r)): dom(2*i,y)
        assert q+(r>0)<=s-w; stats['alpha']=stats.get('alpha',0)+1
    else:
        q=b*b-m; assert A==b and b%2 and q%2 and 0<q<b,("ni alpha ni beta",A,b,m)
        for i in range((b-1)//2):
            for y in range(b): dom(2*i,y)
        for y in range(0,b-q-1,2): R.domino((X(b-2),y,z+dz),(X(b-2),y+1,z+dz),((-1 if mirror else 1),0,0))
        stats['beta']=stats.get('beta',0)+1
def boxring(A,b,c):
    C=rect(A,c); return fingers(C,1,lambda u:b),C   # M2 contient C[0]C[1]=(0,1) du haut
def build(n):
    B,t=box(n); r=n-B; a=t[0]
    if a==1:
        k=n//2; return Ring([(x,0,0) for x in range(k)]+[(x,1,0) for x in range(k-1,-1,-1)]),'plan'
    if B%2==0:
        if a%2==0: A,b,c={(a,a,a):(a,a,a),(a,a,a+1):(a,a+1,a),(a,a+1,a+1):(a+1,a+1,a)}[t]
        else: A,b,c={(a,a,a+1):(a+1,a,a),(a,a+1,a+1):(a+1,a+1,a)}[t]
        assert A*c%2==0 and r<A*b
        R,_=boxring(A,b,c)
        if r: layer(R,A,b,r,c-1,1)
        return R,'4.1'
    s=isqrt(r)
    if s*s!=r or r==1:
        R,C=boxring(a,a,a-1); q=a*a-1
        mir=not R.edge((0,0,0),(1,0,0))
        layer(R,a,a,q,0,-1,mir); assert h(r+1)==h(r) or r==1
        layer(R,a,a,r+1,a-2,1); return R,('(i)' if r>1 else '(iii)')+(' miroir' if mir else '')
    t=s; assert t%2 and 3<=t<=a-2
    p=[]
    for k,y in enumerate(range(a-1,-1,-1)): p+=[(x,y) for x in (range(t-1) if k%2==0 else range(t-2,-1,-1))]
    for y in range(a-3): p+=[(x,y) for x in (range(t-1,a) if y%2==0 else range(a-1,t-2,-1))]
    p+=[(x,a-3) for x in range(t-1,a)]
    for k,x in enumerate(range(a-1,t-2,-1)): p+=[(x,a-2),(x,a-1)] if k%2==0 else [(x,a-1),(x,a-2)]
    assert p[0]==(0,a-1) and p[-1]==(t-1,a-1) and len(p)==a*a
    C=[(x,a) for x in range(t-1,-1,-1)]+p; ok(C)   # C[t-1]=u0,C[t]=v
    sp={(x,a) for x in range(t)}|{(0,a-1)}
    R=fingers(C,(t-1)%2,lambda u:t if u in sp else a)
    for y in range(t,a-1,2): R.domino((1,y,a-1),(1,y+1,a-1),(-1,0,0))
    return R,'(ii)'
def check(R,n):
    v0=next(iter(R.nx)); v=v0;k=0
    while True:
        w=R.nx[v]; assert sum(abs(a-b) for a,b in zip(v,w))==1; v=w;k+=1
        if v==v0: break
    S=set(R.nx); assert k==n==len(S)
    e=sum(((x+1,y,z) in S)+((x,y+1,z) in S)+((x,y,z+1) in S) for x,y,z in S); return e-n
if __name__=="__main__":
    N0,N=int(sys.argv[1]),int(sys.argv[2]); cas={}; exc=[]; step=int(sys.argv[3]) if len(sys.argv)>3 else 2
    for n in range(N0,N+1,step):
        R,c=build(n); K=check(R,n); d=2*n-sigma(n)-K; cas[c]=cas.get(c,0)+1
        a=round((n-1)**(1/3)); e=int(a>=3 and a%2==1 and a**3+1==n)
        assert d==e,(n,c,d,e)
        if d: exc.append(n)
    print("n=%d..%d pas %d OK"%(N0,N,step),cas,stats,"exceptions",exc)
