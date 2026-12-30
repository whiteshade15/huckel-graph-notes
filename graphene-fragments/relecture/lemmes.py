# Test direct des lemmes B et C (mots -> courbes) et du lemme D (mots -> serie), avec inversions recomptees par la definition.
import sys, random
from formule_ref import pmin,types,A,coef,c
E=[(1,0),(0,1),(-1,1),(-1,0),(0,-1),(1,-1)]   # e0..e5, base (e0,e1)
def norm(w):
    w=list(w); s=sum(w)
    while s>=6: w=[w[-1]-6]+w[:-1]; s-=6
    while s<0: w=w[1:]+[w[0]+6]; s+=6
    return tuple(w)
def inv(w):   # paires j<k, j mod p, w(j)>w(k) ; renvoie nombre et differences
    p=len(w); D=[]
    lo=min(w)
    for j in range(p):
        k=j+1
        while True:
            q,r=divmod(k,p)
            if lo+6*q>=w[j]: break
            if w[j]>w[r]+6*q: D.append(w[j]-w[r]-6*q)
            k+=1
    return len(D),D
def niveaux(a,K):
    p=sum(a); L={norm([i for i in range(6) for _ in range(a[i])])}; yield L
    for _ in range(K):
        M=set()
        for w in L:
            for j in range(p):
                x=w[j]; y=w[j+1] if j+1<p else w[0]+6
                if x<y:
                    v=list(w)
                    if j+1<p: v[j],v[j+1]=y,x
                    else: v[j],v[0]=y,x-6
                    M.add(norm(v))
        L=M; yield L
def courbe(w):
    P=[(0,0)]
    for l in w: d=E[l%6]; P.append((P[-1][0]+d[0],P[-1][1]+d[1]))
    return P
def aire(P): return sum(P[i][0]*P[i+1][1]-P[i+1][0]*P[i][1] for i in range(len(P)-1))
def canon(P):
    S=set(); mx=min(P)
    for i in range(len(P)-1): S.add((P[i][0]-mx[0],P[i][1]-mx[1],P[i+1][0]-P[i][0],P[i+1][1]-P[i][1]))
    return frozenset(S)
# formes de support des 6 cotes : cote i porte par e_i, X a gauche -> minimiser det(e_i, x)
def det(u,v): return u[0]*v[1]-u[1]*v[0]
def lemmeB(P,p,rnd):
    V=P[:-1]; m=[min(det(E[i],v) for v in V) for i in range(6)]
    # longueurs des cotes de K : sommet i = intersection des droites i et i+1
    def inter(i):
        a,b=E[i],E[(i+1)%6]; # det(a,x)=m_i , det(b,x)=m_{i+1}; det(a,b)=1 ; x = (m_i b - m_{i+1} a)... signe : x=s a+t b, det(a,x)=t, det(b,x)=-s
        t=m[i]; s=-m[(i+1)%6]; return (s*a[0]+t*b[0],s*a[1]+t*b[1])
    I=[inter(i) for i in range(6)]
    def le(i):
        d=(I[i][0]-I[i-1][0],I[i][1]-I[i-1][1]); e=E[i]; q=d[0]*e[0]+d[1]*e[1] ; n=e[0]**2+e[1]**2
        assert q%n==0 and (q//n*e[0],q//n*e[1])==d and q>=0; return q//n
    h=sum(le(i) for i in range(6)); assert p-1<=h<=p
    for _ in range(rnd):
        C=[random.choice([j for j in range(p) if det(E[i],V[j])==m[i]]) for i in range(6)]
        L=[(C[(i+1)%6]-C[i])%p for i in range(6)]
        assert sum(L)==p, ("ordre",L)
        exc=0
        for i in range(6):
            let=[tuple(P[(C[i]+t)%p+1][q]-P[(C[i]+t)%p][q] for q in (0,1)) for t in range(L[i])]
            bad=[E.index(x) for x in let if E.index(x) not in (i,(i+1)%6)]
            exc+=len(bad); assert all(b in((i-1)%6,(i+2)%6) for b in bad)
        assert exc<=1 and h+exc==p
    return h
NM=int(sys.argv[1]); tot=0; hh={}; mxd=0
B={int(l.split()[0]):int(l.split()[2]) for l in open("boite-24.txt")}
for N in range(1,NM+1):
    p=pmin(N); seen=set(); n=0
    for a in types(p):
        if A(a)<N: continue
        k=(A(a)-N)//2
        L=list(niveaux(a,k))[-1]
        for w in L:
            i,D=inv(w); assert i==k; assert all(d in(1,2) for d in D)
            q=w+(w[0]+6,); assert all(-2<=q[j+1]-q[j]<=2 for j in range(p))
            P=courbe(w); assert P[-1]==(0,0) and len(set(P))==p and aire(P)==N
            h=lemmeB(P,p,6 if N<=40 else 1); hh[p-h]=hh.get(p-h,0)+1
            seen.add(canon(P)); n+=1
    assert len(seen)==n==c(N)==B.get(N,n),(N,n,len(seen),B.get(N)); tot+=n
print("lemmes B,C : N<=%d, %d formes, toutes simples, d'aire N, distinctes, nombre = comptage sans hypothese ; p-h : %s"%(NM,tot,hh))
# Lemme D
import itertools
nt=0
def serie(a,K):
    p=sum(a); s=[1]+[0]*K
    for m in a:
        for j in range(1,min(m,K)+1):
            for i in range(j,K+1): s[i]+=s[i-j]
    return [s[i]-(s[i-p] if i>=p else 0) for i in range(K+1)]
for p,K in ((2,8),(3,8),(4,8),(5,8),(6,8),(7,8)):
    for a in itertools.product(range(p+1),repeat=6):
        if sum(a)!=p or sum(x>0 for x in a)<2: continue
        if p>=6 and random.random()>(.25 if p==6 else .1): continue
        L=[len(x) for x in niveaux(a,K)]; assert L==serie(a,K),(a,L,serie(a,K)); nt+=1
print("lemme D :",nt,"types (p=2..7, inversions 0..8, donc au-dela de p) conformes")
for p in (2,3,4,5,6):
    for i in range(6):
        a=[0]*6; a[i]=p; assert [len(x) for x in niveaux(a,8)]==serie(a,8)
print("lemme D vrai aussi pour un seul a_i non nul (p=2..6) : hypothese superflue")
