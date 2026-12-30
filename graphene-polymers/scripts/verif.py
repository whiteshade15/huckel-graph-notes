"""Constructions et formules : contacts maximaux sur le nid d'abeilles.
Usage : python3 verif.py [NMAX=3000] ; compare aussi a enum36.txt s'il est present.
Atomes = triangles du reseau triangulaire, hexagones = points. Tout est entier."""
import sys,os
from math import isqrt
D=[(1,0),(1,-1),(0,-1),(-1,0),(-1,1),(0,1)]
def csqrt(m): r=isqrt(m); return r if r*r==m else r+1
def p(n):                       # perimetre minimal de n triangles (Harary-Harborth)
    s=csqrt(6*n); return s if (s-n)%2==0 else s+1
def W(n): return (n-p(n))//2+1
def P(n):
    if n%2 or n<6 or n==8: return -1
    if n%4==2:
        h=(n-2)//4; q=1
        q=(1+csqrt(1+24*h))//2
        while q*(q-1)<6*h: q+=1
        while (q-1)*(q-2)>=6*h: q-=1
        return 2*h+1-q
    h=n//4; k=1
    while 3*k*(k+1)//2<h: k+=1
    exc= k>=2 and 3*k*(k+1)//2==h
    return (n-3-p(n+1))//2-(1 if exc else 0)
def spiral(N):
    A=[(0,0)];x=y=0;d=0;j=0
    while len(A)<N:
        for _ in range(j//3+1): x+=D[d][0];y+=D[d][1];A.append((x,y))
        d=(d+1)%6;j+=1
    return A[:N]
def tris(q):
    x,y=q; return [(x,y,0),(x-1,y,1),(x-1,y,0),(x-1,y-1,1),(x,y-1,0),(x,y-1,1)]
def nb(t):
    x,y,k=t; return [(x,y,1),(x-1,y,1),(x,y-1,1)] if k==0 else [(x,y,0),(x+1,y,0),(x,y+1,0)]
def ring(A):
    """anneau = bord de la reunion des hexagones A ; verifie que c'est UN cycle simple ; renvoie (longueur, contacts)"""
    cnt={}
    for a in A:
        for t in tris(a): cnt[t]=cnt.get(t,0)+1
    # deux atomes voisins t,u ont en commun 2 points ; l'arete est au bord ssi exactement un des deux est dans A
    S=set(A)
    def pts(t):
        x,y,k=t; return {(x,y),(x+1,y),(x,y+1)} if k==0 else {(x+1,y),(x,y+1),(x+1,y+1)}
    adj={}
    for t in cnt:
        l=[u for u in nb(t) if len((pts(t)&pts(u))&S)==1]
        if l: assert len(l)==2,(t,l); adj[t]=l
    s=next(iter(adj)); prev=None;cur=s;L=0
    while True:
        a,b=adj[cur]; nx=a if a!=prev else b
        prev,cur=cur,nx;L+=1
        if cur==s:break
    assert L==len(adj),"plusieurs cycles"
    e=sum(u in adj for t in adj for u in nb(t))//2
    return L,e-L
def ring_n(n):
    if n%4==2: return spiral((n-2)//4)
    h=n//4; A=spiral(h-1); q=1
    if h==3: pass
    s=set(A)
    def ngb(z): return [w for w in ((z[0]+a,z[1]+b) for a,b in D) if w in s]
    B=spiral(h+1); per=lambda m: next(q for q in range(1,10**6) if q*(q-1)>=6*m)
    if h==3: return A+[z for z in [(1,-1),(0,1),(0,-1),(1,0)] if z not in s and len(ngb(z))==2][:1]
    tip=A[-1]
    if per(h-1)==per(h+1):      # cas A : z' = pointe + 2e + (tour a droite - e)
        e=(B[-1][0]-B[-2][0],B[-1][1]-B[-2][1]); i=D.index(e); r=D[(i+1)%6]
        z=(tip[0]+e[0]+r[0],tip[1]+e[1]+r[1])
    else:                       # cas B : voisin exterieur commun des deux derniers points
        e=(tip[0]-A[-2][0],tip[1]-A[-2][1]); i=D.index(e); l=D[(i+5)%6]
        z=(A[-2][0]+l[0],A[-2][1]+l[1])
    g=ngb(z); assert len(g)==2 and (g[0][0]-g[1][0],g[0][1]-g[1][1]) in D,(n,g)
    return A+[z]
def walk(N):
    """spirale de triangles : hexagone puis bandes successives autour"""
    # bandes : cote k de l'hexagone courant ; on suit les bandes en tournant
    path=[]; cor=[[1,0],[0,1],[-1,1],[-1,0],[0,-1],[1,-1]]
    # hexagone de cote 1 centre (0,0)
    path=[(0,0,0),(-1,0,1),(-1,0,0),(-1,-1,1),(0,-1,0),(0,-1,1)]
    occ=set(path)
    # suite : a chaque pas, voisin libre de la pointe ayant le plus de voisins occupes, sinon tourner
    while len(path)<N:
        c=[u for u in nb(path[-1]) if u not in occ]
        best=max(c,key=lambda u:(sum(v in occ for v in nb(u)),))
        if len(c)==2:
            sc=[sum(v in occ for v in nb(u)) for u in c]
            if sc[0]==sc[1]:   # regarder un coup plus loin : longer le bord
                def look(u): return max((sum(v in occ or v==u for v in nb(w)) for w in nb(u) if w not in occ),default=0)
                best=max(c,key=look)
        path.append(best);occ.add(best)
    return path[:N]
if __name__=="__main__":
    N=int(sys.argv[1]) if len(sys.argv)>1 else 3000
    bad=0
    for n in list(range(6,N+1,2)):
        if n==8: continue
        L,c=ring(ring_n(n))
        if (L,c)!=(n,P(n)): bad+=1; print("ANNEAU",n,L,c,P(n))
    print("anneaux construits et egaux a la formule, 6 <= n <=",N,": echecs =",bad)
    w=walk(N);occ=set();c=0;bw=0
    for i,t in enumerate(w):
        if i: assert w[i-1] in nb(t)
        c+=sum(v in occ for v in nb(t))-(1 if i else 0);occ.add(t)
        if c!=W(i+1): bw+=1; print("CHAINE",i+1,c,W(i+1)) if bw<5 else None
    assert len(occ)==len(w); print("chaines construites, n <=",N,": echecs =",bw)
    f=os.path.join(os.path.dirname(os.path.abspath(__file__)),"enum36.txt")
    if os.path.exists(f):
        r=[tuple(map(int,l.split())) for l in open(f)]
        d=[x for x in r if x[1]!=W(x[0]) or x[2]!=P(x[0])]
        print("enumeration exhaustive, n <=",len(r),": desaccords =",d)
    print("n P(n) :",[(n,P(n)) for n in range(6,62,2) if P(n)>=0]); print("W(1..42) :",[W(n) for n in range(1,43)])
