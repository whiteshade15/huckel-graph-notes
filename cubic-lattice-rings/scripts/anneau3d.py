"""Anneaux de contacts maximaux sur Z^3 : construit un anneau pour chaque n pair et recompte tout.
Usage : python3 anneau3d.py [NMAX=3000]"""
import sys,os
from math import isqrt
def h(m): # demi-perimetre minimal de m cases = ceil(2 sqrt m)
    r=isqrt(4*m); return r if r*r==4*m else r+1
def base(n):
    a=1
    while (a+1)**3<=n: a+=1
    for (x,y,z) in ((a+1,a+1,a),(a+1,a,a),(a,a,a)):
        if x*y*z<=n: return a,(x,y,z)
def sigma(n):
    a,(x,y,z)=base(n); r=n-x*y*z; return x*y+y*z+x*z+(h(r) if r else 0)
class R:
    def __init__(s): s.adj={}
    def add(s,u,v): s.adj.setdefault(u,set()).add(v); s.adj.setdefault(v,set()).add(u)
    def rem(s,u,v): s.adj[u].remove(v); s.adj[v].remove(u)
    def dom(s,u,v,d):   # domino pose sur l'arete uv dans la direction d
        assert v in s.adj[u],("arete absente",u,v)
        p=tuple(i+j for i,j in zip(u,d)); q=tuple(i+j for i,j in zip(v,d)); assert p not in s.adj and q not in s.adj
        s.rem(u,v); s.add(u,p); s.add(p,q); s.add(q,v)
def rect(A,c):
    """cycle hamiltonien du rectangle A x c (cases (x,z)), A*c pair ; lignes z=0 et z=c-1 entieres dans le cycle si c pair, z=c-1 sinon"""
    if c%2==0:   # dents horizontales, dos en x=0
        P=[(x,c-1) for x in range(A)]
        for z in range(c-2,-1,-1):
            t=range(A-1,0,-1) if (c-1-z)%2==1 else range(1,A)
            if z==0: t=range(A-1,-1,-1)
            P+=[(x,z) for x in t]
        P+=[(0,z) for z in range(1,c-1)]
        return P
    assert A%2==0 # dents verticales, dos = ligne du haut
    P=[(x,c-1) for x in range(A)]
    for x in range(A-1,-1,-1):
        t=range(c-2,-1,-1) if (A-1-x)%2==0 else range(0,c-1)
        P+=[(x,z) for z in t]
    return P
def fingers(cyc,first,depth):
    """cyc : cycle de la tranche ; first : indice i tel que (cyc[i],cyc[i+1]) est dans M1 ; depth(cell)"""
    L=len(cyc); r=R(); assert L%2==0
    for k in range(0,L,2):
        u,v,w=cyc[(first+k)%L],cyc[(first+k+1)%L],cyc[(first+k+2)%L]
        d=depth(u); assert depth(v)==d
        U=[(u[0],y,u[1]) for y in range(d)]; V=[(v[0],y,v[1]) for y in range(d)]
        for p in (U,V):
            for i in range(d-1): r.add(p[i],p[i+1])
        r.add(U[-1],V[-1]); r.add((v[0],0,v[1]),(w[0],0,w[1]))
    return r
def layer(r,A,b,z,dz,m,x0rev=False):
    """pose m cases (m pair) en couche au-dela de z, demi-perimetre h(m)"""
    if m==0: return
    s=h(m); X=(lambda x:A-1-x) if x0rev else (lambda x:x)
    w=next((w for w in range(2,A+1,2) if 0<s-w<=b and w*(s-w)>=m),None)
    if w:
        D=m//2;k=w//2
        for i in range(k):
            for y in range(D//k+(1 if i<D%k else 0)):
                if y==0: r.dom((X(2*i),0,z),(X(2*i+1),0,z),(0,0,dz))
                else:   r.dom((X(2*i),y-1,z+dz),(X(2*i+1),y-1,z+dz),(0,1,0)) if False else down(r,(X(2*i),X(2*i+1)),y,z,dz)
    else:  # A=b impair, m = b^2-q, q impair < b
        assert A==b and b%2==1 and s==2*b,(A,b,m)
        q=b*b-m; assert 0<q<b and q%2==1
        for i in range((b-1)//2):
            for y in range(b): 
                if y==0: r.dom((X(2*i),0,z),(X(2*i+1),0,z),(0,0,dz))
                else: down(r,(X(2*i),X(2*i+1)),y,z,dz)
        for y in range(0,b-q,2): r.dom((X(b-1),y,z),(X(b-1),y+1,z),(0,0,dz))
def down(r,xs,y,z,dz): r.dom((xs[0],y-1,z+dz),(xs[1],y-1,z+dz),(0,1,0))
def path_odd(a,t):
    """chemin hamiltonien du carre a x a de (0,a-1) a (t-1,a-1), a,t impairs, 3<=t<=a-2"""
    P=[]
    for i in range(a):
        z=a-1-i; xs=range(t-1) if i%2==0 else range(t-2,-1,-1); P+=[(x,z) for x in xs]
    for i in range(a-3):
        xs=range(t-1,a) if i%2==0 else range(a-1,t-2,-1); P+=[(x,i) for x in xs]
    P+=[(x,a-3) for x in range(t-1,a)]
    for i,x in enumerate(range(a-1,t-2,-1)):
        P+=[(x,a-2),(x,a-1)] if i%2==0 else [(x,a-1),(x,a-2)]
    return P
def ring(n):
    a,bx=base(n); exc=False
    if n in(4,6):
        c=rect(n//2,2); r=R(); [r.add((c[i][0],0,c[i][1]),(c[i-1][0],0,c[i-1][1])) for i in range(n)]; return r,exc
    V=bx[0]*bx[1]*bx[2]; m=n-V
    if V%2==0:
        if bx==(a+1,a,a): A,b,c=(a+1,a,a) if a%2 else (a,a+1,a)
        elif bx==(a,a,a): A,b,c=a,a,a
        else: A,b,c=a+1,a+1,a
        if m: 
            C=rect(A,c); r=fingers(C,1,lambda p:b)  # M1 ne contient pas (0,1) du haut
            layer(r,A,b,c-1,1,m)
        else: r=fingers(rect(A,c),1,lambda p:b)
        return r,exc
    if m==1: exc=True
    t=isqrt(m)
    if m==1 or t*t!=m:
        r=fingers(rect(a,a-1),1,lambda p:a)
        layer(r,a,a,a-2,1,m+1)
        # bas : a^2-1 cases ; aretes de M2 sur la ligne z=0
        try: layer(r,a,a,0,-1,a*a-1)
        except AssertionError:
            r=fingers(rect(a,a-1),1,lambda p:a); layer(r,a,a,a-2,1,m+1); layer(r,a,a,0,-1,a*a-1,True)
        return r,exc
    P=path_odd(a,t); C=P+[(x,a) for x in range(t-1,-1,-1)]
    L=len(C) # M1 contient (dernier, premier) = ((0,a),(0,a-1))
    r=fingers(C,L-1,lambda p:t if p[1]==a or p==(0,a-1) else a)
    w=P[1]
    for y in range(t,a,2): r.dom((w[0],y,w[1]),(w[0],y+1,w[1]),tuple(i-j for i,j in zip((0,0,a-1),(w[0],0,w[1]))))
    return r,exc
def check(r):
    ad=r.adj; assert all(len(v)==2 for v in ad.values())
    s=next(iter(ad));p=None;c=s;L=0
    while True:
        x=[u for u in ad[c] if u!=p][0]; p,c=c,x; L+=1
        if c==s: break
    for u in ad:
        for v in ad[u]: assert sum(abs(i-j) for i,j in zip(u,v))==1
    e=sum((x+1,y,z) in ad for x,y,z in ad)+sum((x,y+1,z) in ad for x,y,z in ad)+sum((x,y,z+1) in ad for x,y,z in ad)
    assert L==len(ad); return L,e
if __name__=="__main__":
    N=int(sys.argv[1]) if len(sys.argv)>1 else 3000; bad=0; ex=[]
    for n in range(4,N+1,2):
        r,e=ring(n); L,E=check(r); want=3*n-sigma(n)-(1 if e else 0)
        if e: ex.append(n)
        if L!=n or E!=want: bad+=1; print("ECHEC",n,L,E,want)
    print("anneaux n <=",N,"echecs",bad,"exceptions",ex)
    f=os.path.join(os.path.dirname(os.path.abspath(__file__)),"b007818.txt")
    if os.path.exists(f):
        T=[tuple(map(int,l.split())) for l in open(f) if l.strip() and l[0]!='#']
        print("formule = A007818 pour n <=",len(T),":",all(e==3*n-sigma(n) for n,e in T))
    print([(n,2*n-sigma(n)-(1 if ring(n)[1] else 0)) for n in range(4,66,2)])
